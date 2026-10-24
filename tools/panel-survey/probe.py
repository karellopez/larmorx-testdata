# SPDX-License-Identifier: Apache-2.0
"""Metadata-only probe of OpenNeuro datasets (never downloads image data).

usage:
  probe.py info <ds> [tag]                 snapshot, description, summary -> meta/<ds>/info.json
  probe.py ls <ds> <tag> [dir/sub/dir]     list a directory of the snapshot (sizes)
  probe.py tree <ds> <tag> <dir>           list a directory recursively (sizes)
  probe.py get <ds> <tag> <path> [...]     fetch small text files (json/tsv/txt, <= 3 MB)
"""

import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(ROOT, "meta")
GQL = "https://openneuro.org/crn/graphql"
TEXT_EXT = (".json", ".tsv", ".csv", ".txt", ".md", "README", "CHANGES", "LICENSE", ".bval", ".bvec")


def gql(query):
    req = urllib.request.Request(
        GQL, data=json.dumps({"query": query}).encode(), headers={"content-type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        d = json.load(r)
    if d.get("errors") and not d.get("data"):
        raise SystemExit(str(d["errors"])[:500])
    return d["data"]


def outdir(ds):
    p = os.path.join(META, ds)
    os.makedirs(p, exist_ok=True)
    return p


def info(ds, tag=None):
    if tag is None:
        tag = gql('{ dataset(id:"%s") { latestSnapshot { tag } } }' % ds)["dataset"]["latestSnapshot"]["tag"]
    q = (
        '{ snapshot(datasetId:"%s", tag:"%s") { tag hexsha created size '
        "description { Name License Authors DatasetDOI HowToAcknowledge ReferencesAndLinks Funding } "
        "summary { subjects sessions modalities tasks totalFiles size subjectMetadata { participantId age sex group } } } "
        ' dataset(id:"%s") { metadata { dxStatus ages affirmedDefaced affirmedConsent species studyDomain } snapshots { tag created } } }'
    ) % (ds, tag, ds)
    d = gql(q)
    json.dump(d, open(os.path.join(outdir(ds), "info.json"), "w"), indent=1)
    s = d["snapshot"]
    desc = s["description"] or {}
    summ = s["summary"] or {}
    md = (d["dataset"] or {}).get("metadata") or {}
    print(f"{ds} tag={s['tag']} hexsha={s['hexsha']} created={s['created']} size={int(s['size'] or 0)/1e9:.2f} GB")
    print("  Name:", desc.get("Name"))
    print("  License:", desc.get("License"))
    print("  DOI:", desc.get("DatasetDOI"))
    print("  Authors:", (desc.get("Authors") or [])[:8])
    print("  HowToAcknowledge:", (desc.get("HowToAcknowledge") or "")[:400])
    print("  Refs:", [str(x)[:200] for x in (desc.get("ReferencesAndLinks") or [])][:4])
    print("  subjects:", len(summ.get("subjects") or []), "sessions:", summ.get("sessions"), "modalities:", summ.get("modalities"), "tasks:", summ.get("tasks"))
    print("  metadata:", {k: md.get(k) for k in ("dxStatus", "affirmedDefaced", "affirmedConsent", "studyDomain")})
    print("  snapshots:", [x["tag"] for x in (d["dataset"] or {}).get("snapshots") or []])


def listing(ds, tag, tree=None):
    if tree:
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files(tree:"%s") { id filename size directory annexed urls } } }' % (ds, tag, tree)
    else:
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files { id filename size directory annexed urls } } }' % (ds, tag)
    return gql(q)["snapshot"]["files"]


def resolve(ds, tag, path):
    files = listing(ds, tag)
    if not path:
        return files
    for part in path.strip("/").split("/"):
        hit = [f for f in files if f["filename"] == part and f["directory"]]
        if not hit:
            raise SystemExit(f"no directory {part!r} in {path!r}")
        files = listing(ds, tag, hit[0]["id"])
    return files


def ls(ds, tag, path=""):
    files = resolve(ds, tag, path)
    for f in files:
        kind = "d" if f["directory"] else ("a" if f["annexed"] else "g")
        print(f"  {kind} {int(f['size'] or 0)/1e6:10.3f} MB  {path + '/' if path else ''}{f['filename']}")
    return files


def tree(ds, tag, path, files=None, out=None):
    if out is None:
        out = []
    if files is None:
        files = resolve(ds, tag, path)
    for f in files:
        p = f"{path}/{f['filename']}" if path else f["filename"]
        if f["directory"]:
            tree(ds, tag, p, listing(ds, tag, f["id"]), out)
        else:
            out.append((p, int(f["size"] or 0), f["annexed"], f["urls"]))
            print(f"  {int(f['size'] or 0)/1e6:10.3f} MB  {p}")
    return out


def get(ds, tag, path):
    if not path.endswith(TEXT_EXT):
        raise SystemExit(f"refusing non-text file {path}")
    url = f"https://openneuro.org/crn/datasets/{ds}/snapshots/{tag}/files/" + urllib.parse.quote(path.replace("/", ":"))
    with urllib.request.urlopen(url, timeout=120) as r:
        data = r.read(3_000_001)
    if len(data) > 3_000_000:
        raise SystemExit(f"{path} larger than 3 MB")
    dest = os.path.join(outdir(ds), path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "wb").write(data)
    pass  # saved


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "info":
        info(*a)
    elif cmd == "ls":
        ls(*a)
    elif cmd == "tree":
        out = tree(a[0], a[1], a[2])
        json.dump(out, open(os.path.join(outdir(a[0]), "tree_" + a[2].replace("/", "_") + ".json"), "w"), indent=0)
    elif cmd == "get":
        for p in a[2:]:
            get(a[0], a[1], p)


def scan(ds, sub=None, maxjson=12):
    """Latest snapshot; top-level files; one subject's tree; its JSON sidecars summarized."""
    import subprocess
    tag = gql('{ dataset(id:"%s") { latestSnapshot { tag } } }' % ds)["dataset"]["latestSnapshot"]["tag"]
    info(ds, tag)
    top = listing(ds, tag)
    jsons = [f["filename"] for f in top if f["filename"].endswith(".json") and not f["directory"]]
    subs = [f for f in top if f["directory"] and f["filename"].startswith("sub-")]
    print(f"  top-level json: {jsons[:15]}; {len(subs)} subject dirs; other dirs: {[f['filename'] for f in top if f['directory'] and not f['filename'].startswith('sub-')]}")
    for j in jsons:
        if j not in ("dataset_description.json",) and len(jsons) < 40:
            try:
                get(ds, tag, j)
            except Exception as e:
                print("  get failed", j, e)
    get(ds, tag, "dataset_description.json")
    if any(f["filename"] == "participants.tsv" for f in top):
        try:
            get(ds, tag, "participants.tsv")
        except SystemExit as e:
            print(" ", e)
    if not subs:
        return
    s = [f for f in subs if f["filename"] == sub] if sub else subs[:1]
    if not s:
        raise SystemExit(f"no {sub}")
    out = tree(ds, tag, s[0]["filename"], listing(ds, tag, s[0]["id"]))
    json.dump(out, open(os.path.join(outdir(ds), "tree_" + s[0]["filename"] + ".json"), "w"), indent=0)
    n = 0
    for p, size, annexed, urls in out:
        if p.endswith(".json") and n < maxjson:
            try:
                get(ds, tag, p)
                n += 1
            except Exception as e:
                print("  get failed", p, e)
    sys.stdout.flush()
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts", "compact.py"), outdir(ds)])


if __name__ == "__main__" and sys.argv[1] == "scan":
    scan(sys.argv[2], *(sys.argv[3:4] or [None]))
