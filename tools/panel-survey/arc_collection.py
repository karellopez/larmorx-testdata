# SPDX-License-Identifier: Apache-2.0
"""Write ``catalog/openneuro-ds004884.toml``: the panel's stroke subject from the Aphasia
Recovery Cohort (OpenNeuro ds004884 v1.0.2), sub-M2079 ses-217, with its manual lesion mask.

URLs and sizes come from the snapshot's listing (OpenNeuro's GraphQL API); SHA-256s are filled
in by ``fetch_new.py``. Why this subject and session: ``docs/sources/openneuro-ds004884.md``
(the lesion masks of ds004884 are all drawn on a T2w; this session's T2w and T1w align by their
headers to about 1 mm, measured with ``arc_align.sh`` and ``arc_motion.py``).

usage: arc_collection.py <catalog dir>
"""

from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

DS, TAG = "ds004884", "1.0.2"
SUB, SES = "sub-M2079", "ses-217"
GQL = "https://openneuro.org/crn/graphql"
P = f"{SUB}/{SES}"
STEM = f"{SUB}_{SES}"

FILES = {
    "dataset_description.json": (
        ["json"],
        "BIDS dataset description; its License field (CC0) and HowToAcknowledge (Gibson et al., "
        "Sci Data 2024) are the licence and citation evidence.",
    ),
    "participants.tsv": (
        ["tsv"],
        "Participants table: sub-M2079 is a man of 58 at his stroke, global aphasia (WAB-AQ "
        "25.3) measured 217 days after it; the session label is that day.",
    ),
    "participants.json": (["json"], "Descriptions of the participants table's columns."),
    "task-naming40_bold.json": (
        ["json", "func", "bold"],
        "Top-level sidecar inherited by the naming task's BOLD (TaskName).",
    ),
    "task-rest_bold.json": (
        ["json", "func", "bold"],
        "Top-level sidecar inherited by the rest BOLD (TaskName).",
    ),
    f"{P}/anat/{STEM}_acq-tfl3p2_run-3_T1w.nii.gz": (
        ["nifti", "anat", "T1w", "real", "edge-case"],
        "MPRAGE (Siemens TrioTim 3 T, 1 mm, GRAPPA 2, TI 0.925 s) of a left-hemisphere stroke "
        "217 days old, 176 mL lesion (the mask's volume): brain extraction, segmentation and "
        "template registration with a large lesion.",
    ),
    f"{P}/anat/{STEM}_acq-tfl3p2_run-3_T1w.json": (
        ["json", "anat", "T1w"],
        "BIDS sidecar of the T1w.",
    ),
    f"{P}/anat/{STEM}_acq-spc3_run-4_T2w.nii.gz": (
        ["nifti", "anat", "T2w", "real", "edge-case"],
        "T2-SPACE (1 mm, sagittal) of the same session: the image the lesion mask was drawn on "
        "(the mask sidecar's SpatialReference).",
    ),
    f"{P}/anat/{STEM}_acq-spc3_run-4_T2w.json": (
        ["json", "anat", "T2w"],
        "BIDS sidecar of the T2w.",
    ),
    f"{P}/func/{STEM}_task-naming40_acq-epfid2_dir-AP_run-2_bold.nii.gz": (
        ["nifti", "func", "bold", "real", "edge-case"],
        "Picture-naming BOLD with sparse sampling for overt speech: TR 10 s, of which the first "
        "2 s acquire 33 ascending slices (DelayTime 8 s); single-band, PhaseEncodingDirection j-.",
    ),
    f"{P}/func/{STEM}_task-naming40_acq-epfid2_dir-AP_run-2_bold.json": (
        ["json", "func", "bold"],
        "BIDS sidecar of the naming BOLD.",
    ),
    f"{P}/func/{STEM}_task-rest_acq-epfidp2p2_dir-AP_run-9_bold.nii.gz": (
        ["nifti", "func", "bold", "real"],
        "Resting-state BOLD of the same session: TR 1.85 s, 34 descending slices of 3 mm (gap "
        "0.6 mm), GRAPPA 2, single-band, PhaseEncodingDirection j-.",
    ),
    f"{P}/func/{STEM}_task-rest_acq-epfidp2p2_dir-AP_run-9_bold.json": (
        ["json", "func", "bold"],
        "BIDS sidecar of the rest BOLD.",
    ),
    f"derivatives/lesion_masks/{P}/anat/{STEM}_acq-spc3_run-4_T2w_desc-lesion_mask.nii.gz": (
        ["nifti", "anat", "mask", "real", "edge-case"],
        "The manual lesion mask, drawn by the dataset's authors on the session's T2w and stored "
        "on its grid (not the T1w's): the panel's ground-truth lesion.",
    ),
    f"derivatives/lesion_masks/{P}/anat/{STEM}_acq-spc3_run-4_T2w_desc-lesion_mask.json": (
        ["json", "anat", "mask"],
        "Sidecar of the lesion mask.",
    ),
}


def gql(query: str) -> list[dict]:
    req = urllib.request.Request(
        GQL,
        data=json.dumps({"query": query}).encode(),
        headers={"content-type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["data"]["snapshot"]["files"]


def listing(tree: str = "") -> list[dict]:
    args = f'(tree:"{tree}")' if tree else ""
    q = '{ snapshot(datasetId:"%s", tag:"%s") { files%s { id filename size directory annexed urls } } }'
    return gql(q % (DS, TAG, args))


def lookup(path: str) -> dict:
    files = listing()
    parts = path.split("/")
    for part in parts[:-1]:
        files = listing(next(f["id"] for f in files if f["filename"] == part and f["directory"]))
    return next(f for f in files if f["filename"] == parts[-1])


def main() -> None:
    catalog = Path(sys.argv[1])
    out = [
        "# Provenance, licence and file rationale: docs/sources/openneuro-ds004884.md\n",
        "\n[collection]\n",
        'id = "openneuro-ds004884"\n',
        'title = "Aphasia Recovery Cohort (OpenNeuro ds004884)"\n',
        'licence = "CC0-1.0"\n',
        'source_url = "https://openneuro.org/datasets/ds004884/versions/1.0.2"\n',
        'version = "1.0.2 (git 0885e5939abc8f909a175dd782369b7afc3fdd08)"\n',
        'doi = "10.18112/openneuro.ds004884.v1.0.2"\n',
        'citation = "Gibson M, Newman-Norlund R, Bonilha L, Fridriksson J, Hickok G, Hillis AE, '
        "den Ouden DB, Rorden C (2024). The Aphasia Recovery Cohort, an open-source chronic stroke "
        "repository. Scientific Data 11:981. doi:10.1038/s41597-024-03819-7. Dataset: OpenNeuro "
        'ds004884 v1.0.2, doi:10.18112/openneuro.ds004884.v1.0.2"\n',
        'description = "A chronic stroke (sub-M2079, 58 at the stroke, global aphasia; Siemens '
        "TrioTim 3 T), session 217 days after it: MPRAGE T1w, T2-SPACE, sparse picture-naming and rest "
        "BOLD, and the authors' manual lesion mask (176 mL, left hemisphere), drawn on the T2w and "
        'stored on its grid."\n',
    ]
    for path, (tags, desc) in FILES.items():
        f = lookup(path)
        snap = (
            f"https://openneuro.org/crn/datasets/{DS}/snapshots/{TAG}/files/"
            + urllib.parse.quote(path.replace("/", ":"))
        )
        urls = [*[u for u in (f.get("urls") or []) if u.startswith("https://")][:1], snap]
        tier = "full" if path.endswith(".nii.gz") else "smoke"
        out += [
            "\n[[files]]\n",
            f'path = "openneuro/{DS}/{path}"\n',
            'sha256 = ""  # filled in at fetch\n',
            f"size = {int(f['size'])}\n",
            f'tier = "{tier}"\n',
            "urls = [" + ", ".join(f'"{u}"' for u in dict.fromkeys(urls)) + "]\n",
            "tags = [" + ", ".join(f'"{t}"' for t in [*tags, "panel"]) + "]\n",
            f'description = "{desc}"\n',
        ]
    (catalog / f"openneuro-{DS}.toml").write_text("".join(out), encoding="utf-8")
    print(f"wrote {catalog / f'openneuro-{DS}.toml'}: {len(FILES)} files")


if __name__ == "__main__":
    main()
