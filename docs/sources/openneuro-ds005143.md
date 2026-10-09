# openneuro-ds005143

A quaternion that nibabel rejects (b^2+c^2+d^2 slightly above 1). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds005143/versions/1.3.1>: "Spinal Cord fMRI Segmentation  Database (Multi-subject)" |
| Version | snapshot `1.3.1`, dataset git commit `72075f6e93cc6813701aefd187214f802146e21d` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds005143.toml`](../../catalog/openneuro-ds005143.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.3.1 (included in the collection): `"License": "CC0"`.

## Citation
Banerjee R, Kaptan M, Tinnermann A, et al. Spinal Cord fMRI Segmentation Database (Multi-subject). OpenNeuro ds005143 v1.3.1, doi:10.18112/openneuro.ds005143.v1.3.1

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 4 | 84.0 KB |
| **total** | **4** | **84.0 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds005143/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds005143.toml`](../../catalog/openneuro-ds005143.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 4.2 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-unfMSL03/func/sub-unfMSL03_task-rest_rec-MoCoMean_bold.nii.gz` | smoke | 77.3 KB | Non-normalised qform quaternion (b^2+c^2+d^2 = 1 + 9.1e-7, beyond nibabel's tolerance: get_qform() raises 'w2 should be positive') while the sform (code 1) is valid; dim[0] = 4 with one volume; scaled int16; 64x64x10 spinal-cord EPI mean; 77 KB. |
| `task-rest_bold.json` | smoke | 126 B | BIDS top-level sidecar inherited by sub-unfMSL03_task-rest_rec-MoCoMean_bold.nii.gz. |
| `sub-unfMSL03/func/sub-unfMSL03_task-rest_rec-MoCoMean_bold.json` | smoke | 2.3 KB | BIDS sidecar of sub-unfMSL03_task-rest_rec-MoCoMean_bold.nii.gz. |
