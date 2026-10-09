# openneuro-ds002155

A 329 KB header extension before the voxel data. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002155/versions/1.0.0>: "A mesial-to-lateral dissociation for orthographic processing in the visual cortex" |
| Version | snapshot `1.0.0`, dataset git commit `1af1eafa2dd72377d629bcbf2f2929ea43b8dbb9` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds002155.toml`](../../catalog/openneuro-ds002155.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Bouhali F, Bezagu Z, Dehaene S, Cohen L. A mesial-to-lateral dissociation for orthographic processing in the visual cortex. OpenNeuro ds002155 v1.0.0, doi:10.18112/openneuro.ds002155.v1.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 152.5 KB |
| standard | 1 | 12.7 MB |
| **total** | **3** | **12.9 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002155/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002155.toml`](../../catalog/openneuro-ds002155.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 420 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-30/anat/sub-30_T1w.nii.gz` | standard | 12.7 MB | Huge header extension: one ecode-0 extension of 328,992 bytes (dcmstack JSON) puts vox_offset at 329,344; readers that assume vox_offset 352 or read only the first kilobytes break. Also pixdim[4] = 2400 on a 3D image. |
| `sub-30/anat/sub-30_T1w.json` | smoke | 152.1 KB | BIDS sidecar of sub-30_T1w.nii.gz. |
