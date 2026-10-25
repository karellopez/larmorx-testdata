# SPDX-License-Identifier: Apache-2.0
"""Add the tag ``panel`` to every ``[[files]]`` entry of the given collection files (every file of
the panel's collections is a panel file: images, sidecars, dataset descriptions and tables alike,
so that ``fetch --tier full --tag panel`` gives complete BIDS subsets).

usage: tag_all.py <catalog/collection.toml> ...
"""

import re
import sys
from pathlib import Path

for name in sys.argv[1:]:
    p = Path(name)
    text = p.read_text(encoding="utf-8")
    n = 0

    def tag(m: re.Match) -> str:
        global n
        body = m.group(1)
        if '"panel"' in body:
            return m.group(0)
        n += 1
        return f'tags = [{body}, "panel"]' if body.strip() else 'tags = ["panel"]'

    text = re.sub(r"^tags = \[(.*)\]$", tag, text, flags=re.M)
    p.write_text(text, encoding="utf-8")
    print(f"{p.name}: {n} entries tagged")
