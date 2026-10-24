# SPDX-License-Identifier: Apache-2.0
"""Add ``doi`` to each OpenNeuro collection's ``[collection]`` table, from its snapshot's
``dataset_description.json`` (``DatasetDOI``; collections without one are left as they are).

usage: add_doi.py <catalog/collection.toml> ...
"""

import json
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import larmorx_testdata as td

for name in sys.argv[1:]:
    p = Path(name)
    text = p.read_text(encoding="utf-8")
    col = tomllib.loads(text)["collection"]
    ds = col["id"].removeprefix("openneuro-")
    desc = td.get(f"openneuro/{ds}/dataset_description.json")
    doi = (json.loads(desc.read_text(encoding="utf-8-sig")).get("DatasetDOI") or "").strip()
    doi = re.sub(r"^(doi:|https?://doi\.org/)", "", doi)
    if not doi or "doi" in col:
        print(f"{p.name}: {'no DatasetDOI' if not doi else 'has a doi already'}")
        continue
    text = re.sub(r'^(version = ".*")$', rf'\1\ndoi = "{doi}"', text, count=1, flags=re.M)
    p.write_text(text, encoding="utf-8")
    print(f"{p.name}: doi {doi}")
