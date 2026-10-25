# SPDX-License-Identifier: Apache-2.0
"""Write draft catalog collections for the proposed data panel (metadata only).

For each file of the panel spec it resolves size and pinned URLs from the OpenNeuro snapshot
listing. Small text files (JSON/TSV) are fetched and hashed (they are metadata); image files get
no SHA-256 (filled in after approval, when they are fetched and verified).

usage: draft.py <spec.json> <out-dir>
"""

import hashlib
import json
import os
import re
import sys
import tomllib
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(ROOT, "meta")
CATALOG = "/home/karelo/VScode_projects/super_fmriprep/larmorx-testdata/catalog"
GQL = "https://openneuro.org/crn/graphql"
TEXT = (".json", ".tsv", ".txt", ".bval", ".bvec")
_cache = {}


def gql(q):
    req = urllib.request.Request(GQL, data=json.dumps({"query": q}).encode(), headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        d = json.load(r)
    if not d.get("data"):
        raise SystemExit(str(d.get("errors"))[:400])
    return d["data"]


def listing(ds, tag, tree=None):
    key = (ds, tag, tree)
    if key not in _cache:
        t = f'(tree:"{tree}")' if tree else ""
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files%s { id filename size directory annexed urls } } }' % (ds, tag, t)
        _cache[key] = gql(q)["snapshot"]["files"]
    return _cache[key]


def resolve(ds, tag, path):
    parts = path.split("/")
    files = listing(ds, tag)
    for p in parts[:-1]:
        d = [f for f in files if f["filename"] == p and f["directory"]]
        if not d:
            raise SystemExit(f"{ds}: no directory {p} for {path}")
        files = listing(ds, tag, d[0]["id"])
    hit = [f for f in files if f["filename"] == parts[-1] and not f["directory"]]
    if not hit:
        raise SystemExit(f"{ds}: no file {path}")
    return hit[0]


def snapshot_url(ds, tag, path):
    return f"https://openneuro.org/crn/datasets/{ds}/snapshots/{tag}/files/" + urllib.parse.quote(path.replace("/", ":"), safe=":")


def fetch_text(ds, tag, path, urls):
    dest = os.path.join(META, ds, path)
    if not os.path.exists(dest):
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        last = None
        for u in urls:
            try:
                with urllib.request.urlopen(u, timeout=120) as r:
                    data = r.read(5_000_001)
                if len(data) > 5_000_000:
                    raise SystemExit(f"{path}: text file larger than 5 MB")
                open(dest, "wb").write(data)
                break
            except Exception as e:  # try the next URL
                last = e
        else:
            raise SystemExit(f"{path}: {last}")
    data = open(dest, "rb").read()
    return hashlib.sha256(data).hexdigest(), len(data)


def q(s):
    """TOML basic string."""
    return json.dumps(s, ensure_ascii=False)


def existing_paths(cid):
    p = os.path.join(CATALOG, cid + ".toml")
    if not os.path.exists(p):
        return set(), None
    d = tomllib.load(open(p, "rb"))
    return {f["path"] for f in d.get("files", [])}, d


def main(spec_path, out):
    spec = json.load(open(spec_path))
    os.makedirs(out, exist_ok=True)
    summary = []
    for c in spec["collections"]:
        ds, tag = c["dataset"], c["tag"]
        cid = f"openneuro-{ds}"
        have, existing = existing_paths(cid)
        lines = []
        new_files, tagged, total_new, total_panel = [], [], 0, 0
        if c.get("include_existing") and existing is not None:
            known = {f["path"] for f in c["files"]}
            for ef in existing.get("files", []):
                rel = ef["path"].split("/", 2)[2]
                if rel not in known:
                    c["files"].insert(0, {"path": rel, "tags": ef.get("tags", []), "description": ef.get("description", "")})
        for f in c["files"]:
            path = f"openneuro/{ds}/{f['path']}"
            e = resolve(ds, tag, f["path"])
            size = int(e["size"] or 0)
            total_panel += size
            if path in have:
                tagged.append(path)
                continue
            urls = list(e.get("urls") or [])
            own = f"/openneuro.org/{ds}/{f['path']}?"
            alien = [u for u in urls if "s3.amazonaws.com" in u and own not in u]
            if alien:
                # git-annex deduplication: OpenNeuro returned the S3 object of another file with the same
                # content key. Keep it as a fallback (the SHA-256 guards it); the snapshot URL goes first.
                print(f"  note: {path}: S3 URL names another path ({alien[0].split('?')[0].split('openneuro.org/')[-1]})")
                urls = [snapshot_url(ds, tag, f["path"])] + urls
            urls.append(snapshot_url(ds, tag, f["path"]))
            urls = list(dict.fromkeys(urls))
            sha = ""
            if f["path"].endswith(TEXT) or not e["annexed"] and size < 2_000_000 and not f["path"].endswith((".nii", ".nii.gz")):
                sha, n = fetch_text(ds, tag, f["path"], urls)
                if n != size:
                    raise SystemExit(f"{path}: size {n} != listing {size}")
            total_new += size
            new_files.append((f, path, sha, size, urls, e["annexed"]))
        head = []
        if existing is None:
            head += [
                f"# DRAFT (data-panel proposal, {spec['date']}): not yet in the catalog.",
                f"# Provenance, licence and file rationale: docs/sources/{cid}.md (to be written at the merge).",
                "# Image files carry no SHA-256 yet: they are filled in, with the sizes re-checked, when the user",
                "# has approved the panel and the files are fetched and verified (sha256 = \"\" will not load).",
                "",
                "[collection]",
                f"id = {q(cid)}",
                f"title = {q(c['title'])}",
                f"licence = {q(c['licence'])}",
                f"source_url = {q(f'https://openneuro.org/datasets/{ds}/versions/{tag}')}",
                f"version = {q(c['version'])}",
                f"citation = {q(c['citation'])}",
                f"description = {q(c['description'])}",
                "",
            ]
        else:
            head += [
                f"# DRAFT (data-panel proposal, {spec['date']}): ADDITIONS to the existing catalog/{cid}.toml",
                f"# (collection {cid}, version {existing['collection'].get('version')}). Append the [[files]] below;",
                "# image files carry no SHA-256 yet (filled in at fetch, after the user's approval).",
                "# Files already in the collection that join the panel (add the tag \"panel\" to them):",
            ]
            head += [f"#   {p}" for p in tagged] or ["#   (none)"]
            head.append("")
        lines += head
        section = None
        for f, path, sha, size, urls, annexed in new_files:
            dt = f["path"].split("/")[-2] if "/" in f["path"] else "metadata"
            if dt.startswith(("ses-", "sub-")):
                dt = "metadata"
            if dt != section:
                lines.append(f"# --- {dt} ---")
                section = dt
            lines += [
                "[[files]]",
                f"path = {q(path)}",
                f"sha256 = {q(sha)}" + ("" if sha else "  # filled in at fetch"),
                f"size = {size}",
                f"tier = {q(f.get('tier') or ('smoke' if sha else 'full'))}",
                f"urls = [{', '.join(q(u) for u in urls)}]",
                f"tags = [{', '.join(q(t) for t in f['tags'])}]",
                f"description = {q(f['description'])}",
                "",
            ]
        name = f"{cid}.toml" if existing is None else f"{cid}.panel-additions.toml"
        open(os.path.join(out, name), "w").write("\n".join(lines).rstrip() + "\n")
        summary.append((ds, c.get("subject"), len(c["files"]), total_panel, len(new_files), total_new, name))
        print(f"{ds}: {len(c['files'])} panel files, {total_panel/1e6:.1f} MB; new {len(new_files)} files {total_new/1e6:.1f} MB -> {name}")
    json.dump(summary, open(os.path.join(out, "sizes.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
