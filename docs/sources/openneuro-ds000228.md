# openneuro-ds000228

Pediatric T1w and BOLD: a 3.5-year-old's MPRAGE (small head, immature grey/white contrast) and, since the [data panel](../panel.md) (2026-10-24), her BOLD run, acquired in descending slice order. Part of the *age extremes* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000228/versions/1.1.1>: "MRI data of 3-12 year old children and adults during viewing of a short animated film" |
| Version | snapshot `1.1.1`, dataset git commit `11410ae3a012249a68093471c6c95aa6f4d2da41` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09; the panel's additions 2026-10-24 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000228.toml`](../../catalog/openneuro-ds000228.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.1.1 (included in the collection): `"License": "CC0"`.

## Citation
Richardson H, Lisandrelli G, Riobueno-Naylor A, Saxe R (2018). Development of the social brain from age three to twelve years. Nature Communications 9:1027. doi:10.1038/s41467-018-03399-2. Dataset: OpenNeuro ds000228 v1.1.1, doi:10.18112/openneuro.ds000228.v1.1.1

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). Candidates were ranked by participant age (participants.tsv) and image size, and the mid-slices of every candidate were inspected visually. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The youngest subject of the dataset (sub-pixar009) was rejected after visual inspection (cropped, tilted field of view). sub-pixar008 (3.53 years, clean image) was chosen instead; sub-pixar020 (3.59 years) is a documented alternate. The per-image sidecar is unusually large (150 KB).


## The data panel (2026-10-24)
The panel adds the subject's movie-watching BOLD run, its sidecar and the inherited top-level `task-pixar_bold.json`; every file of the collection is tagged `panel`, and the subject has an fMRIPrep 25.2.6 oracle run (`ds000228-sub-pixar008-noreconall`). The dataset's own MRIQC table gives this run a mean FD of 0.37 mm and a tSNR of 66.8 (children with far more motion are in [ds000256](openneuro-ds000256.md)). Every file was checked against the snapshot's content key (git-annex key or git blob id) and every image read to its end (complete).

- **BOLD:** 64 × 64 × 32 × 168, 3 × 3 × 3.3 mm, int16, TR 2 s, 32 slices in **descending** order within 1.93 s (the run's sidecar); Siemens TrioTim, 3 T, `PhaseEncodingDirection` j-, `EffectiveEchoSpacing` 0.5 ms (the top-level sidecar); no `TotalReadoutTime` and no field map.

| File | Defacing | The site may show |
|---|---|---|
| `sub-pixar008/anat/sub-pixar008_T1w.nii.gz` | defaced: the face cut away below the brow; no nose, mouth or eyes (`tools/panel-survey/deface_check.py`) | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 5 | 501.7 KB |
| standard | 1 | 5.4 MB |
| full | 1 | 28.8 MB |
| **total** | **7** | **34.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000228/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000228.toml`](../../catalog/openneuro-ds000228.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.4 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `participants.tsv` | smoke | 16.0 KB | Participants table (Age, Gender, AgeGroup): the evidence for the subject's age. |
| `sub-pixar008/anat/sub-pixar008_T1w.nii.gz` | standard | 5.4 MB | Pediatric T1w of a 3.53-year-old girl (participants.tsv): Siemens Trio MPRAGE, 176x192x192 at 1 mm, scaled int16 (scl_slope 0.0095, scl_inter 310), strongly oblique field of view (~0.56 rad). Small head and low grey/white contrast stress brain extraction and adult-template registration. |
| `sub-pixar008/anat/sub-pixar008_T1w.json` | smoke | 150.4 KB | BIDS sidecar of sub-pixar008_T1w.nii.gz. |
| `task-pixar_bold.json` | smoke | 887 B | Top-level sidecar inherited by the pixar BOLD (RepetitionTime 2, Siemens TrioTim). |
| `sub-pixar008/func/sub-pixar008_task-pixar_bold.nii.gz` | full | 28.8 MB | BOLD of the 3.5-year-old whose T1w is already in the collection: 168 volumes, TR 2 s, 32 slices in descending order (MRIQC mean FD 0.37 mm, tSNR 66.8). |
| `sub-pixar008/func/sub-pixar008_task-pixar_bold.json` | smoke | 333.0 KB | BIDS sidecar (330 KB; SliceTiming descending). |
