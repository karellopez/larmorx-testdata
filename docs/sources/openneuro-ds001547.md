# openneuro-ds001547

An uncompressed statistic map with intent_code NIFTI_INTENT_ZSCORE. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds001547/versions/1.1.0>: "Layer VASO in visual system" |
| Version | snapshot `1.1.0`, dataset git commit `e3076bdd19f5eaceda5bd9a01d6fb43232d41840` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds001547.toml`](../../catalog/openneuro-ds001547.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.1.0 (included in the collection): `"License": "CC0"`.

## Citation
Huber R. Layer VASO in visual system. OpenNeuro ds001547 v1.1.0, doi:10.18112/openneuro.ds001547.v1.1.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 1.4 KB |
| standard | 1 | 3.6 MB |
| **total** | **2** | **3.6 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds001547/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds001547.toml`](../../catalog/openneuro-ds001547.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.4 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-181004LEEV1LGN/stat/BOLDzstat2.nii` | standard | 3.6 MB | Uncompressed z-statistic map with intent_code 5 (NIFTI_INTENT_ZSCORE), float32 162x216x26; stored outside the BIDS layout (sub-*/stat/). |
