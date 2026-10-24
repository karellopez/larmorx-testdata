# SPDX-License-Identifier: Apache-2.0
"""Move the ds004958 collection from sub-fsm02cd to sub-fsm64ps (2026-10-24).

sub-fsm02cd's rest BOLD, as published in snapshot 1.0.0, is a truncated gzip stream (its header
promises 563 volumes; the stream ends after 101.7 of them; the file is exactly 109 MiB, and it
is what OpenNeuro stores: it matches the snapshot's git-annex key). ``fsm_bold.py`` lists every
subject's run; sub-fsm64ps (68, F) has the smallest complete magnitude run (600 volumes) and the
same files as sub-fsm02cd (sbref, spin-echo pair, GRE magnitudes and phase difference, the
4-echo MPRAGE's first echo and RMS image, MP2RAGE UNIT1, T2-SPACE).

The subject's files keep the template's tags and descriptions (subject-specific facts replaced),
with sizes and URLs from the snapshot's listing and ``sha256 = ""`` (``fetch_new.py`` fills them).

usage: fsm_collection.py <catalog/openneuro-ds004958.toml>
"""

from __future__ import annotations

import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

DS, TAG = "ds004958", "1.0.0"
OLD, NEW = "sub-fsm02cd", "sub-fsm64ps"
GQL = "https://openneuro.org/crn/graphql"
_cache: dict[str, list[dict]] = {}


def listing(tree: str = "") -> list[dict]:
    if tree not in _cache:
        args = f'(tree:"{tree}")' if tree else ""
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files%s { id filename size directory annexed urls } } }'
        req = urllib.request.Request(
            GQL, data=json.dumps({"query": q % (DS, TAG, args)}).encode(),
            headers={"content-type": "application/json"},
        )  # fmt: skip
        with urllib.request.urlopen(req, timeout=120) as r:
            _cache[tree] = json.load(r)["data"]["snapshot"]["files"]
    return _cache[tree]


def lookup(rel: str) -> dict:
    files = listing()
    parts = rel.split("/")
    for part in parts[:-1]:
        files = listing(next(f["id"] for f in files if f["filename"] == part and f["directory"]))
    return next(f for f in files if f["filename"] == parts[-1])


FACTS = {
    "Multiband-8 rest BOLD, 104x104x72x563 at 2 mm (dcmstack shape in the sidecar), TR 0.8 s, "
    "PhaseEncodingDirection j-": "Multiband-8 rest BOLD, 104x104x72x600 at 2 mm (uint16; dcmstack shape in "
    "the sidecar), TR 0.8 s, PhaseEncodingDirection j-",
    "Ages and sexes (sub-fsm02cd: 25, F).": "Ages and sexes (sub-fsm64ps: 68, F).",
}


def main() -> None:
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    for a, b in FACTS.items():
        text = text.replace(a, b)
    blocks = text.split("\n[[files]]\n")
    out = [blocks[0]]
    for b in blocks[1:]:
        m = re.search(r'^path = "openneuro/ds004958/(.+)"$', b, re.M)
        rel = m.group(1)
        if OLD in rel:
            rel = rel.replace(OLD, NEW)
            f = lookup(rel)
            snap = (
                f"https://openneuro.org/crn/datasets/{DS}/snapshots/{TAG}/files/"
                + urllib.parse.quote(rel.replace("/", ":"))
            )
            urls = [*[u for u in (f.get("urls") or []) if u.startswith("https://")][:1], snap]
            b = b.replace(m.group(0), f'path = "openneuro/ds004958/{rel}"')
            b = re.sub(r"^sha256 = .*$", 'sha256 = ""  # filled in at fetch', b, flags=re.M)
            b = re.sub(r"^size = \d+$", f"size = {int(f['size'])}", b, flags=re.M)
            b = re.sub(
                r"^urls = \[.*\]$",
                "urls = [" + ", ".join(f'"{u}"' for u in dict.fromkeys(urls)) + "]",
                b,
                flags=re.M,
            )
            b = b.replace(OLD, NEW)
        out.append(b)
    path.write_text("\n[[files]]\n".join(out), encoding="utf-8")
    print(f"{path.name}: {len(blocks) - 1} files, the subject's moved to {NEW}")


if __name__ == "__main__":
    main()
