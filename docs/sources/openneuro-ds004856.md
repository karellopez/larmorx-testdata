# openneuro-ds004856

Philips MPRAGE with extreme scaling (scl_slope 35, scl_inter ~1.16e6). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds004856/versions/1.3.0>: "The Dallas Lifespan Brain Study" |
| Version | snapshot `1.3.0`, dataset git commit `077d0a4e4f32b7c18e3628893a96708ef24e1178` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds004856.toml`](../../catalog/openneuro-ds004856.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.3.0 (included in the collection): `"License": "CC0"`.

## Citation
Park DC, et al. (2025). The Dallas Lifespan Brain Study: A Comprehensive Adult Lifespan Data Set of Brain and Cognitive Aging. Scientific Data 12:846. doi:10.1038/s41597-025-04847-7. Dataset: OpenNeuro ds004856 v1.3.0, doi:10.18112/openneuro.ds004856.v1.3.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 2.1 KB |
| standard | 1 | 5.2 MB |
| **total** | **3** | **5.2 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds004856/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds004856.toml`](../../catalog/openneuro-ds004856.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.4 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-2220/ses-wave1/anat/sub-2220_ses-wave1_acq-MPRAGE_run-1_T1w.nii.gz` | standard | 5.2 MB | Philips MPRAGE stored as int16 with scl_slope 35.32 and scl_inter 1.157e6; PSR storage; slightly oblique (~0.065 rad). |
| `sub-2220/ses-wave1/anat/sub-2220_ses-wave1_acq-MPRAGE_run-1_T1w.json` | smoke | 682 B | BIDS sidecar of sub-2220_ses-wave1_acq-MPRAGE_run-1_T1w.nii.gz. |
