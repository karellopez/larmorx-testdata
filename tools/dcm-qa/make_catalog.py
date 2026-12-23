"""Write the dcm-qa collections, one per licence: a few DICOM files of each public dcm2niix validation set.

    python tools/dcm-qa/make_catalog.py <folder with the sets> <dcm_qa.tsv of larmorx> <larmorx's header_fields>

The sets are github.com/neurolabusc/dcm_qa*, downloaded whole by larmorx's
``validation/investigations/dcm2niix/fetch_dcm_qa.py`` at the commits of its ``dcm_qa.tsv`` (54,627
files, 4 GB: larmorx's own checks use them all). This catalogue holds a selection for tests: of each set
at most four files, from different series, the smallest first, 5 MB at most each. ``header_fields``
(``cargo build --release -p larmorx-dcm2niix --example header_fields``) says which files are images and
what they hold.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]*(/[A-Za-z0-9][A-Za-z0-9._+-]*)*$")
MAKERS = [
    "an unnamed maker",
    "Siemens",
    "GE",
    "Philips",
    "Toshiba",
    "United Imaging",
    "Bruker",
    "Hitachi",
    "Canon",
    "Mediso",
    "MR Solutions",
    "Hyperfine",
]
IDS = {"BSD-2-Clause": "dcm-qa-bsd2", "BSD-3-Clause": "dcm-qa-bsd3", "CC0-1.0": "dcm-qa-cc0"}
COMPRESSED = (
    "",
    ", JPEG 2000",
    ", lossless JPEG",
    ", lossy JPEG",
    ", run lengths",
    ", run lengths",
)


def headers(program: str, paths: list[Path]) -> dict[str, dict[str, str]]:
    names = "".join(f"{p}\n" for p in paths)
    out = subprocess.run([program], input=names, capture_output=True, text=True, errors="replace")
    found = {}
    for part in re.split(r"^=== ", out.stdout, flags=re.M)[1:]:
        name, _, rest = part.partition("\n")
        fields = rest.partition("--- fields\n")[2].splitlines()
        found[name] = dict(line.partition(" ")[::2] for line in fields)
    return found


def main() -> None:
    folder, table, program = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    entries: dict[str, list[str]] = {licence: [] for licence in IDS}
    pages: dict[str, list[str]] = {licence: [] for licence in IDS}
    index = json.loads((ROOT / "catalog/index.json").read_text("utf-8"))
    index = {k: v for k, v in index.items() if not k.startswith("dcm-qa/")}
    for line in table.read_text("utf-8").splitlines()[1:]:
        name, commit, licence, *_ = line.split("\t")
        root = folder / name
        paths = [p for p in root.rglob("*") if p.is_file() and 1000 < p.stat().st_size <= 5_000_000]
        paths = [p for p in paths if NAME.match(p.relative_to(root).as_posix())]
        paths.sort(key=lambda p: (p.stat().st_size, p.relative_to(root).as_posix()))
        chosen, seen = [], set()
        for path, d in ((p, d) for p, d in headers(program, paths[:3000]).items()):
            key = (d["seriesUidCrc"], d["manufacturer"])
            if d["isValid"] == "1" and key not in seen and len(chosen) < 4:
                seen.add(key)
                chosen.append((Path(path), d))
        for path, d in chosen:
            data = path.read_bytes()
            inner = path.relative_to(root).as_posix()
            size = "x".join(d[f"xyzDim[{i}]"] for i in (1, 2, 3, 4))
            maker = MAKERS[int(d["manufacturer"])]
            about = f"{maker}, {size}, {d['bitsAllocated']} bits{COMPRESSED[int(d['compressionScheme'])]}"
            sha = hashlib.sha256(data).hexdigest()
            entries[licence].append(
                f'[[files]]\npath = "dcm-qa/{name}/{inner}"\nsha256 = "{sha}"\nsize = {len(data)}\n'
                f'tier = "{"smoke" if len(data) < 150_000 else "standard"}"\n'
                f'urls = ["https://raw.githubusercontent.com/neurolabusc/{name}/{commit}/{inner}"]\n'
                f'tags = ["dicom"]\ndescription = "{about}."\n'
            )
            pages[licence].append(f"| `{name}/{inner}` | {len(data):,} | {about} |")
            index[f"dcm-qa/{name}/{inner}"] = {"format": "dicom"}
    for licence, ident in IDS.items():
        if not entries[licence]:  # dcm_qa_mrs, the one BSD-3-Clause set, holds spectra only
            continue
        head = (
            f"# Provenance, licence and file rationale: docs/sources/{ident}.md\n"
            f"# Written by tools/dcm-qa/make_catalog.py.\n\n[collection]\n"
            f'id = "{ident}"\ntitle = "DICOM files of the dcm2niix validation sets ({licence})"\n'
            f'licence = "{licence}"\nsource_url = "https://github.com/neurolabusc"\n'
            f'version = "each repository at the commit in its URLs"\n'
            f'citation = "Li X, Morgan PS, Ashburner J, Smith J, Rorden C. The first step for neuroimaging '
            f"data analysis: DICOM to NIfTI conversion. J Neurosci Methods 264:47-56 (2016). "
            f'doi:10.1016/j.jneumeth.2016.03.001"\n'
            f'description = "A few single DICOM files of each public dcm_qa repository under {licence}."\n\n'
        )
        (ROOT / f"catalog/{ident}.toml").write_text(head + "\n".join(entries[licence]), "utf-8")
        page = f"""# {ident}

Single DICOM files from the validation sets the authors of dcm2niix publish for checking it: github.com/neurolabusc, the repositories `dcm_qa*` whose `LICENSE` file is {licence} (GitHub's own reading of each file, checked 2026-12-23).

| | |
|---|---|
| Origin | `https://github.com/neurolabusc/<repository>`, each at the commit in the file's URL |
| Licence | **{licence}**, each repository's `LICENSE` |
| Selection | of each repository at most four images, of different series, the smallest first, 5 MB at most (`tools/dcm-qa/make_catalog.py`) |
| Retrieved | 2026-12-23 |
| Catalog | [`catalog/{ident}.toml`](../../catalog/{ident}.toml) |

larmorx's own checks use the repositories whole (54,627 files): its `validation/investigations/dcm2niix/fetch_dcm_qa.py` downloads them at the same commits. Four repositories without a licence (`dcm_validate`, `dcm_qa_elekta`, `dcm_qa_idc`, `dcm_qa_varian`) are not used.

## Files

| File | Bytes | What it is |
|---|---:|---|
"""
        text = page + "\n".join(pages[licence]) + "\n"
        (ROOT / f"docs/sources/{ident}.md").write_text(text, "utf-8")
    text = json.dumps(dict(sorted(index.items())), indent=1, sort_keys=True) + "\n"
    (ROOT / "catalog/index.json").write_text(text, "utf-8")


if __name__ == "__main__":
    main()
