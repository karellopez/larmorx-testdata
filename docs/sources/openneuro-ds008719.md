# openneuro-ds008719

sform-only header with unspecified units (xyzt_units 0). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds008719/versions/1.0.0>: "CIRM: high-resolution T1w and dual-echo pCASL in coronary artery disease and controls" |
| Version | snapshot `1.0.0`, dataset git commit `6877c97ef0e40c360802f595bfb0073aaedc3ec8` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds008719.toml`](../../catalog/openneuro-ds008719.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Gauthier CJ. CIRM: high-resolution T1w and dual-echo pCASL in coronary artery disease and controls. OpenNeuro ds008719 v1.0.0, doi:10.18112/openneuro.ds008719.v1.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 2.3 KB |
| standard | 1 | 2.4 MB |
| **total** | **3** | **2.4 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds008719/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds008719.toml`](../../catalog/openneuro-ds008719.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 496 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-001/anat/sub-001_T1w.nii.gz` | standard | 2.4 MB | xyzt_units 0 (spatial units unspecified, must be assumed mm) together with qform_code 0 / sform_code 2; int16 192x256x256. |
| `sub-001/anat/sub-001_T1w.json` | smoke | 1.9 KB | BIDS sidecar of sub-001_T1w.nii.gz. |
