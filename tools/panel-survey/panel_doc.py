# SPDX-License-Identifier: Apache-2.0
"""The generated tables of ``docs/panel.md``, from ``panel.toml`` and the catalog: the datasets,
the coverage matrix and the credits. Each table sits between ``<!-- generated: <name> -->`` and
``<!-- end: <name> -->``; the prose around them is written by hand.

usage: panel_doc.py [--check]   (--check: fail if docs/panel.md is not up to date)
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import larmorx_testdata as td
from larmorx_testdata.catalog import REPO_ROOT

LICENCE_NOTE = {
    "CC0-1.0": "none (public-domain dedication); cite the dataset",
    "PDDL-1.0": "none (public-domain dedication); the authors ask to be cited",
    "CC-BY-4.0": "attribution on every page that shows it, with the changes made",
    "CC-BY-SA": "attribution, and images adapted from it shared under CC BY-SA",
}


def mb(n: int) -> str:
    return f"{n / 1e6:,.1f} MB"


def datasets(panel) -> str:
    rows = ["| # | Dataset (subject) | What it adds | Licence | Files | Size | fMRIPrep oracle run |",
            "|---:|---|---|---|---:|---:|---|"]  # fmt: skip
    total_n = total_b = 0
    for i, d in enumerate(panel, 1):
        files = d.files()
        n, b = len(files), sum(e.size for e in files)
        total_n, total_b = total_n + n, total_b + b
        who = d.subject + (f", {d.session}" if d.session else "")
        age = f"{d.age} y" if d.age.replace(".", "", 1).isdigit() else d.age
        extra = [x for x in (age, d.sex) if x]
        if extra:
            who += ", " + ", ".join(extra)
        run = f"`{d.fmriprep_run}`" + (
            f" ({d.fmriprep_options})" if d.fmriprep_options != "--fs-no-reconall" else ""
        )
        rows.append(
            f"| {i} | [{d.id}](sources/{d.collection.id}.md) ({who}) | {d.role} | {d.collection.licence} "
            f"| {n} | {mb(b)} | {run} |"
        )
    rows.append(f"| | **Total** | | | **{total_n}** | **{mb(total_b)}** | |")
    return "\n".join(rows)


def coverage(panel) -> str:
    head = "| Criterion | " + " | ".join(str(i) for i in range(1, len(panel) + 1)) + " | Datasets |"
    rows = [head, "|---|" + "---|" * len(panel) + "---:|"]
    group = None
    for cid, label, g in panel.criteria:
        if g != group:
            rows.append(f"| **{g}** |" + " |" * len(panel) + " |")
            group = g
        marks = ["x" if cid in d.covers else "" for d in panel]
        rows.append(f"| {label} | " + " | ".join(marks) + f" | {sum(1 for m in marks if m)} |")
    return "\n".join(rows)


def credits(panel) -> str:
    rows = ["| Dataset | Licence | What it requires | Citation |", "|---|---|---|---|"]
    for d in panel:
        c = d.collection
        doi = getattr(c, "doi", "")
        rows.append(
            f"| {d.id}" + (f" (doi:{doi})" if doi else "") + f" | {c.licence} | "
            f"{LICENCE_NOTE.get(c.licence, c.licence)} | {c.citation} |"
        )
    return "\n".join(rows)


def render(text: str) -> str:
    panel = td.panel()
    for name, fn in (("datasets", datasets), ("coverage", coverage), ("credits", credits)):
        block = f"<!-- generated: {name} -->\n{fn(panel)}\n<!-- end: {name} -->"
        text, n = re.subn(
            rf"<!-- generated: {name} -->.*?<!-- end: {name} -->",
            lambda _m, block=block: block,
            text,
            flags=re.S,
        )
        if n != 1:
            raise SystemExit(f"docs/panel.md: no '{name}' block")
    return text


def main() -> None:
    path = REPO_ROOT / "docs" / "panel.md"
    old = path.read_text(encoding="utf-8")
    new = render(old)
    if "--check" in sys.argv:
        if new != old:
            raise SystemExit("docs/panel.md is not up to date: run tools/panel-survey/panel_doc.py")
        print("docs/panel.md is up to date")
        return
    path.write_text(new, encoding="utf-8")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
