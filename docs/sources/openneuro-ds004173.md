# openneuro-ds004173

The data panel's **T1w head motion**: the same MPRAGE of one 64.6-year-old woman (sub-603309, Siemens Prisma 3 T) acquired three times in one session: still, and with slight and with strong instructed head motion, rated 1, 2 and 3 by the dataset's experts. See [`../panel.md`](../panel.md).

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds004173/versions/1.0.2>: "Movement-related artefacts (MR-ART) dataset" |
| Version | snapshot `1.0.2`, dataset git commit `fb45b349f21faa4b65ad23089788bbea30d07d74` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file also matches the snapshot's own content key (git-annex `MD5E` key or git blob id) |
| Retrieved | 2026-10-24 |
| Licence | **CC0-1.0** |
| DOI | 10.18112/openneuro.ds004173.v1.0.2 |
| Catalog | [`catalog/openneuro-ds004173.toml`](../../catalog/openneuro-ds004173.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.2 (in the collection): `"License": "CC0"`; `HowToAcknowledge` asks to cite the data descriptor below.

## Citation
Nárai Á, Hermann P, Auer T, Kemenczky P, Szalma J, Homolya I, Somogyi E, Vakli P, Weiss B, Vidnyánszky Z (2022). Movement-related artefacts (MR-ART) dataset of matched motion-corrupted and clean structural MRI brain scans. Scientific Data 9:630. doi:10.1038/s41597-022-01694-8. Dataset: OpenNeuro ds004173 v1.0.2, doi:10.18112/openneuro.ds004173.v1.0.2.

## Selection
`derivatives/scores.tsv` (in the collection) rates each scan 1 (good), 2 (medium) or 3 (bad). 35 of the 148 subjects have exactly the grades 1, 2 and 3 for `standard`, `headmotion1` and `headmotion2`; sub-603309 is the oldest of them (64.64, F, `participants.tsv`). fMRIPrep's oracle run is anatomical only (`--anat-only`); it merges the three T1w into its T1w template.

## Checked after the fetch
- **Scanner:** Siemens Prisma, 3 T; MPRAGE, TR 2.3 s, TI 0.9 s, GRAPPA 2, series `MPRAGE_conventional`, `MPRAGE_move1`, `MPRAGE_move2`.
- **Images:** three of 192 × 256 × 256 at 1 mm, scaled int16 (each with its own scale factor), RAS. The strong-motion scan shows ringing and blurring throughout.
- Every image read to its end: complete.

## Defacing
The README calls the data anonymised; OpenNeuro: "affirmed defaced". Checked on the fetched files:

| File | Result | The site may show |
|---|---|---|
| `sub-603309/anat/sub-603309_acq-standard_T1w.nii.gz` | defaced: the face cut away at the eyes; no nose or mouth | the head |
| `sub-603309/anat/sub-603309_acq-headmotion1_T1w.nii.gz` | defaced, as the standard scan | the head |
| `sub-603309/anat/sub-603309_acq-headmotion2_T1w.nii.gz` | defaced, as the standard scan | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 6 | 24.9 KB |
| full | 3 | 34.7 MB |
| **total** | **9** | **34.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds004173/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds004173.toml`](../../catalog/openneuro-ds004173.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.1 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `participants.tsv` | smoke | 2.8 KB | Ages and sexes (sub-603309: F, 64.64). |
| `derivatives/scores.tsv` | smoke | 14.0 KB | Expert quality scores per scan (1 good, 2 medium, 3 bad). |
| `sub-603309/anat/sub-603309_acq-standard_T1w.nii.gz` | full | 11.0 MB | MPRAGE without motion (score 1): the clean reference. |
| `sub-603309/anat/sub-603309_acq-standard_T1w.json` | smoke | 2.3 KB | BIDS sidecar. |
| `sub-603309/anat/sub-603309_acq-headmotion1_T1w.nii.gz` | full | 11.5 MB | Same protocol with slight instructed head motion (score 2). |
| `sub-603309/anat/sub-603309_acq-headmotion1_T1w.json` | smoke | 2.3 KB | BIDS sidecar. |
| `sub-603309/anat/sub-603309_acq-headmotion2_T1w.nii.gz` | full | 12.1 MB | Same protocol with strong instructed head motion (score 3): ringing and blurring artefacts. |
| `sub-603309/anat/sub-603309_acq-headmotion2_T1w.json` | smoke | 2.3 KB | BIDS sidecar. |
