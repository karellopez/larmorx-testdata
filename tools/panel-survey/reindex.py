# SPDX-License-Identifier: Apache-2.0
"""Regenerate ``catalog/index.json`` for the catalog's current files, keeping the committed
entry of every file already indexed (so an unchanged file's entry never changes, e.g. an error
message that names the checkout's path) and dropping entries of files no longer listed.

usage: reindex.py   (run from the repository root; needs nibabel)
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from larmorx_testdata.catalog import REPO_ROOT, default_catalog  # noqa: E402
from larmorx_testdata.fetch import get  # noqa: E402
from larmorx_testdata.index import describe, write_index  # noqa: E402

path = REPO_ROOT / "catalog" / "index.json"
old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
index = {}
for entry in default_catalog().select(tier="full"):
    index[entry.path] = old[entry.path] if entry.path in old else describe(entry, get(entry))
write_index(dict(sorted(index.items())))
print(f"{len(index)} entries; {len(set(index) - set(old))} new, {len(set(old) - set(index))} dropped")
