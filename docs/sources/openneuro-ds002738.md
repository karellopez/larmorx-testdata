# openneuro-ds002738

float64 data and a real 5D image. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002738/versions/1.0.2>: "rewardBeast" |
| Version | snapshot `1.0.2`, dataset git commit `205cc43a60649c3a46c98bdc9f634de9777d92db` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds002738.toml`](../../catalog/openneuro-ds002738.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.2 (included in the collection): `"License": "CC0"`.

## Citation
Wimmer GE, Li J, Gorgolewski KJ, Poldrack RA. rewardBeast. OpenNeuro ds002738 v1.0.2, doi:10.18112/openneuro.ds002738.v1.0.2 (related preprint doi:10.1101/158964)

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 2.0 KB |
| standard | 2 | 7.3 MB |
| **total** | **4** | **7.3 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002738/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002738.toml`](../../catalog/openneuro-ds002738.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 494 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-269/func/sub-269_task-reward_run-1_sbref.nii.gz` | standard | 3.1 MB | Single-band reference stored as float64, 100x100x64, LPS. |
| `task-reward_sbref.json` | smoke | 1.5 KB | BIDS top-level sidecar inherited by sub-269_task-reward_run-1_sbref.nii.gz. |
| `sub-384/fmap/sub-384_magnitude.nii.gz` | standard | 4.2 MB | Real 5D image: dim[0] = 5, shape 128x128x36x2x1 (two echoes along the 4th axis plus a singleton 5th), float32, LPS. |
