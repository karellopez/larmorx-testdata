# openneuro-ds002169

IPL storage orientation (first axis inferior). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002169/versions/1.0.0>: "CCD" |
| Version | snapshot `1.0.0`, dataset git commit `52bd4a5bdc87af9d1ca056e2e63824eac72a5283` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds002169.toml`](../../catalog/openneuro-ds002169.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Jiang J, Wang S-F, Guo W, Fernandez C, Wagner AD. CCD. OpenNeuro ds002169 v1.0.0, doi:10.18112/openneuro.ds002169.v1.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 375 B |
| standard | 1 | 12.5 MB |
| **total** | **2** | **12.5 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002169/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002169.toml`](../../catalog/openneuro-ds002169.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 375 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-01/anat/sub-01_T1w.nii.gz` | standard | 12.5 MB | IPL storage orientation (first voxel axis points inferior: axial slices stacked along axis 0), unscaled int16, AFNI header extension (ecode 4). |
