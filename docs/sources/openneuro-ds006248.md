# openneuro-ds006248

Uncompressed clinical coronal acquisition with thick slices. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds006248/versions/1.0.0>: "Open-Access Multimodal Dataset of Pituitary Adenoma" |
| Version | snapshot `1.0.0`, dataset git commit `1b8ebd1f1171049c7f4258ea41933e7b8ee6c06e` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds006248.toml`](../../catalog/openneuro-ds006248.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Cerny M, Majovsky M, Valosek J, et al. Open-access multiparametric MRI dataset of pituitary adenoma and benchmark analysis of five segmentation models. Scientific Data (under review at release). Dataset: OpenNeuro ds006248 v1.0.0, doi:10.18112/openneuro.ds006248.v1.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 2.8 KB |
| standard | 1 | 6.8 MB |
| **total** | **3** | **6.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds006248/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds006248.toml`](../../catalog/openneuro-ds006248.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 2.6 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-003/anat/sub-003_acq-CECor_T1w.nii` | standard | 6.8 MB | Uncompressed .nii; clinical contrast-enhanced coronal T1w stored LIP, 512x512x13 at 0.31x0.31x2.8 mm (very anisotropic, few slices). |
| `sub-003/anat/sub-003_acq-CECor_T1w.json` | smoke | 229 B | BIDS sidecar of sub-003_acq-CECor_T1w.nii. |
