# SPDX-License-Identifier: Apache-2.0
"""Turn the approved panel drafts into catalog files (run once, 2026-10-24).

The drafts (written by ``draft.py`` from ``panel-spec.json``) are of two kinds:

- ``openneuro-<ds>.toml``: a new collection; copied into ``catalog/`` with the catalog's usual
  header line instead of the draft's;
- ``openneuro-<ds>.panel-additions.toml``: ``[[files]]`` appended to an existing collection, and,
  in its comments, the existing files that join the panel: the tag ``panel`` is added to them.

Image files keep ``sha256 = ""`` until ``fetch_new.py`` has downloaded and hashed them (the
catalog refuses to load until then, on purpose).

usage: assemble.py <draft dir> <catalog dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HEADER = "# Provenance, licence and file rationale: docs/sources/{id}.md\n"


def add_tag(text: str, path: str, tag: str = "panel") -> str:
    """Add ``tag`` to the tags of the ``[[files]]`` block whose path is ``path``."""
    start = text.find(f'path = "{path}"\n')
    if start < 0:
        raise SystemExit(f"not in the catalog: {path}")
    end = text.find("[[files]]", start)
    end = len(text) if end < 0 else end
    block = text[start:end]
    m = re.search(r"^tags = \[(.*)\]$", block, re.M)
    if not m:
        raise SystemExit(f"no tags line: {path}")
    tags = [t.strip() for t in m.group(1).split(",") if t.strip()]
    if f'"{tag}"' in tags:
        return text
    tags.append(f'"{tag}"')
    block = block[: m.start()] + f"tags = [{', '.join(tags)}]" + block[m.end() :]
    return text[:start] + block + text[end:]


def main() -> None:
    drafts, catalog = Path(sys.argv[1]), Path(sys.argv[2])
    for d in sorted(drafts.glob("openneuro-*.toml")):
        text = d.read_text(encoding="utf-8")
        if d.name.endswith(".panel-additions.toml"):
            cid = d.name.removesuffix(".panel-additions.toml")
            target = catalog / f"{cid}.toml"
            cat = target.read_text(encoding="utf-8")
            existing = re.findall(r"^#   (\S+)$", text, re.M)
            for p in existing:
                cat = add_tag(cat, p)
            body = text[text.find("\n# ---") + 1 :] if "\n# ---" in text else ""
            if "[[files]]" in body:
                cat = cat.rstrip("\n") + "\n\n# --- the data panel (2026-10-24) ---\n" + body
            target.write_text(cat, encoding="utf-8")
            print(f"{target.name}: {len(existing)} files tagged, {body.count('[[files]]')} added")
        else:
            cid = d.stem
            lines = text.splitlines(keepends=True)
            i = 0
            while i < len(lines) and lines[i].startswith("#"):
                i += 1
            out = HEADER.format(id=cid) + "".join(lines[i:])
            (catalog / d.name).write_text(out, encoding="utf-8")
            print(f"{d.name}: new collection, {out.count('[[files]]')} files")


if __name__ == "__main__":
    main()
