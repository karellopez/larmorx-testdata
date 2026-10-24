# SPDX-License-Identifier: Apache-2.0
"""The "Files" section of a ``docs/sources/<collection>.md`` page, from the catalog (the format
of the existing pages): files and sizes per tier, then one row per file with its rationale.

usage: sources_files.py <collection id> [--write]   (--write replaces the page's "## Files"
section, everything from that heading to the end, keeping the prose above it)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from larmorx_testdata.catalog import REPO_ROOT, TIERS, default_catalog


def human(n: int) -> str:
    for unit, k in (("GB", 1e9), ("MB", 1e6), ("KB", 1e3)):
        if n >= k:
            return f"{n / k:.1f} {unit}"
    return f"{n} B"


def section(cid: str) -> str:
    cat = default_catalog()
    files = [e for e in cat if e.collection.id == cid]
    root = files[0].path.split("/")[0] + "/" + files[0].path.split("/")[1] + "/"
    lines = ["## Files", "", "| Tier | Files | Size |", "|---|---:|---:|"]
    for t in TIERS:
        sel = [e for e in files if e.tier == t]
        if sel:
            lines.append(f"| {t} | {len(sel)} | {human(sum(e.size for e in sel))} |")
    lines.append(f"| **total** | **{len(files)}** | **{human(sum(e.size for e in files))}** |")
    lines += [
        "",
        "Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's "
        f"root in the catalog (`{root}`). SHA-256, URLs and tags are in "
        f"[`catalog/{cid}.toml`](../../catalog/{cid}.toml). Every file is tagged `panel`.",
        "",
        "| File | Tier | Size | Why it is in the set |",
        "|---|---|---:|---|",
    ]
    for e in files:
        lines.append(
            f"| `{e.path.removeprefix(root)}` | {e.tier} | {human(e.size)} | {e.description} |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    cid = sys.argv[1]
    text = section(cid)
    if "--write" in sys.argv:
        page = REPO_ROOT / "docs" / "sources" / f"{cid}.md"
        old = page.read_text(encoding="utf-8")
        head = old.split("\n## Files\n")[0].rstrip("\n")
        page.write_text(head + "\n\n\n" + text, encoding="utf-8")
        print(f"wrote {page}")
    else:
        print(text)


if __name__ == "__main__":
    main()
