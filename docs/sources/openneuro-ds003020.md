# openneuro-ds003020

A truncated uncompressed NIfTI as published (negative test). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003020/versions/4.0.0>: "An fMRI dataset during a passive natural language listening task" |
| Version | snapshot `4.0.0`, dataset git commit `eabe82f1478de096d6a7670363b9088cc9584199` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003020.toml`](../../catalog/openneuro-ds003020.toml) |

## Licence evidence
`dataset_description.json` of snapshot 4.0.0 (included in the collection): `"License": "CC0"`.

## Citation
LeBel A, Wagner L, Jain S, et al. (2023). A natural language fMRI dataset for voxelwise encoding models. Scientific Data 10:555. doi:10.1038/s41597-023-02437-z. Dataset: OpenNeuro ds003020 v4.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The file is truncated *in the published snapshot* (its git-annex key records the 9,906-byte size), not by our download.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 3 | 11.5 KB |
| **total** | **3** | **11.5 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003020/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003020.toml`](../../catalog/openneuro-ds003020.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.2 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-UTS10/ses-5/func/sub-UTS10_ses-5_task-wheretheressmoke_run-4_bold.nii` | smoke | 9.9 KB | CORRUPT as published: an uncompressed .nii of 9,906 bytes whose header declares 84x84x54x311 uint16 (~274 MB of voxels). Negative test: readers must report a truncated file instead of crashing or reading garbage. |
| `task-wheretheressmoke_bold.json` | smoke | 397 B | BIDS top-level sidecar inherited by sub-UTS10_ses-5_task-wheretheressmoke_run-4_bold.nii. |
