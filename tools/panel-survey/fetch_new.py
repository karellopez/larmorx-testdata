# SPDX-License-Identifier: Apache-2.0
"""Download the catalog entries that have no SHA-256 yet, hash them, and check every entry of the
given collections against OpenNeuro's own content keys.

For each ``[[files]]`` entry of the given collection files:

1. if ``sha256 = ""``: download it from its URLs (in order) into the downloader's cache
   (``<cache>/data/<path>``), check the size, write the SHA-256 into the TOML file and the
   cache's hash record;
2. check the local file against the snapshot's listing on OpenNeuro: an annexed file's id is its
   git-annex key (``MD5E-s<size>--<md5>`` or ``SHA256E-...``), a file kept in git has its git
   blob id (SHA-1 of ``blob <size>\\0<content>``); both must match.

Writes a JSON report (``--report``). Network only; nothing is executed from the data.

usage: fetch_new.py [--jobs 3] [--report out.json] <catalog/collection.toml> ...
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tomllib
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from larmorx_testdata.fetch import cache_dir

GQL = "https://openneuro.org/crn/graphql"
UA = {"User-Agent": "larmorx-testdata (+https://github.com/karellopez/larmorx-testdata)"}
_listings: dict[tuple[str, str, str], list[dict]] = {}


def gql(query: str) -> dict:
    req = urllib.request.Request(
        GQL,
        data=json.dumps({"query": query}).encode(),
        headers={"content-type": "application/json", **UA},
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)["data"]
        except OSError:
            if attempt == 3:
                raise
    raise AssertionError


def listing(ds: str, tag: str, tree: str = "") -> list[dict]:
    key = (ds, tag, tree)
    if key not in _listings:
        args = f'(tree:"{tree}")' if tree else ""
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files%s { id filename size directory annexed } } }'
        _listings[key] = gql(q % (ds, tag, args))["snapshot"]["files"]
    return _listings[key]


def upstream(ds: str, tag: str, rel: str) -> dict | None:
    files = listing(ds, tag)
    parts = rel.split("/")
    for part in parts[:-1]:
        hit = [f for f in files if f["filename"] == part and f["directory"]]
        if not hit:
            return None
        files = listing(ds, tag, hit[0]["id"])
    hit = [f for f in files if f["filename"] == parts[-1] and not f["directory"]]
    return hit[0] if hit else None


def digests(path: Path) -> dict:
    sha, md5 = hashlib.sha256(), hashlib.md5()
    size = path.stat().st_size
    git = hashlib.sha1(f"blob {size}\0".encode())
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            sha.update(chunk)
            md5.update(chunk)
            git.update(chunk)
    return {"sha256": sha.hexdigest(), "md5": md5.hexdigest(), "git": git.hexdigest(), "size": size}


def download(entry: dict, dest: Path) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    errors = []
    for url in entry["urls"]:
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r, part.open("wb") as out:
                shutil.copyfileobj(r, out, 1 << 20)
            if part.stat().st_size != entry["size"]:
                raise OSError(f"{part.stat().st_size} bytes, the catalog says {entry['size']}")
            part.replace(dest)
            return url
        except OSError as exc:
            errors.append(f"{url}: {exc}")
            part.unlink(missing_ok=True)
    raise SystemExit(f"could not download {entry['path']}:\n  " + "\n  ".join(errors))


def check(entry: dict, ds: str, tag: str) -> dict:
    dest = cache_dir() / "data" / entry["path"]
    row = {"path": entry["path"]}
    if not entry["sha256"] or not dest.exists():
        row["downloaded_from"] = download(entry, dest)
    d = digests(dest)
    row.update(d)
    if entry["sha256"] and entry["sha256"] != d["sha256"]:
        row["problem"] = "SHA-256 differs from the catalog"
    rel = entry["path"].split("/", 2)[2]
    up = upstream(ds, tag, rel)
    if up is None:
        row["upstream"] = "not found in the snapshot listing"
        row["problem"] = row.get("problem", "") + " not in the listing"
        return row
    row["upstream"] = up["id"]
    m = re.match(r"^(MD5E|SHA256E)-s(\d+)--([0-9a-f]+)", up["id"])
    if m:
        want = d["md5"] if m.group(1) == "MD5E" else d["sha256"]
        ok = int(m.group(2)) == d["size"] and m.group(3) == want
    else:
        ok = up["id"] == d["git"]
    row["upstream_match"] = ok
    if not ok:
        row["problem"] = row.get("problem", "") + " upstream key differs"
    return row


def fill(toml: Path, hashes: dict[str, str]) -> int:
    text = toml.read_text(encoding="utf-8")
    n = 0
    for path, sha in hashes.items():
        start = text.find(f'path = "{path}"\n')
        if start < 0:
            continue
        end = text.find("[[files]]", start)
        end = len(text) if end < 0 else end
        block = text[start:end]
        new = re.sub(
            r'^sha256 = ""(  # filled in at fetch)?$', f'sha256 = "{sha}"', block, flags=re.M
        )
        if new != block:
            n += 1
            text = text[:start] + new + text[end:]
    toml.write_text(text, encoding="utf-8")
    return n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("tomls", nargs="+", type=Path)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--report", type=Path)
    args = ap.parse_args()
    report = []
    for toml in args.tomls:
        doc = tomllib.loads(toml.read_text(encoding="utf-8"))
        col = doc["collection"]
        tag = col["source_url"].rstrip("/").rsplit("/", 1)[-1]
        ds = col["id"].removeprefix("openneuro-")
        entries = [f for f in doc.get("files", []) if "panel" in f.get("tags", [])]
        with ThreadPoolExecutor(args.jobs) as pool:
            rows = list(pool.map(check, entries, [ds] * len(entries), [tag] * len(entries)))
        new = {
            r["path"]: r["sha256"] for r, e in zip(rows, entries, strict=True) if not e["sha256"]
        }
        n = fill(toml, new)
        for r in rows:
            rec = cache_dir() / "hashes" / f"{r['path']}.sha256"
            rec.parent.mkdir(parents=True, exist_ok=True)
            if "problem" not in r:
                rec.write_text(r["sha256"] + "\n", encoding="ascii")
        bad = [r for r in rows if "problem" in r]
        print(f"{toml.name}: {len(rows)} files checked, {n} hashes filled in, {len(bad)} problems")
        for r in bad:
            print(f"  PROBLEM {r['path']}: {r['problem']}")
        report += rows
    if args.report:
        args.report.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
