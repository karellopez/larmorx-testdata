# openneuro-ds004199

A label image with intent_code NIFTI_INTENT_LABEL. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds004199/versions/1.0.6>: "An open presurgery MRI dataset of people with epilepsy and focal cortical dysplasia type II" |
| Version | snapshot `1.0.6`, dataset git commit `df7eff349056648098d3e080b7577d6f22fdd67f` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds004199.toml`](../../catalog/openneuro-ds004199.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.6 (included in the collection): `"License": "CC0"`.

## Citation
Schuch F, Walger L, Schmitz M, David B, Bauer T, et al. An open presurgery MRI dataset of people with epilepsy and focal cortical dysplasia type II. OpenNeuro ds004199 v1.0.6, doi:10.18112/openneuro.ds004199.v1.0.6

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 7.5 KB |
| **total** | **2** | **7.5 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds004199/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds004199.toml`](../../catalog/openneuro-ds004199.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.0 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-00053/anat/sub-00053_acq-traacpcVNS_FLAIR_roi.nii.gz` | smoke | 6.5 KB | Lesion ROI with intent_code 1002 (NIFTI_INTENT_LABEL), int16, raw scl_slope 0; 6.5 KB. |
