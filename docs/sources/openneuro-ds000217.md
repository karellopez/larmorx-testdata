# openneuro-ds000217

qform-only headers (sform_code 0) in sagittal PIR and PLS storage orders. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000217/versions/1.0.0>: "Route Learning" |
| Version | snapshot `1.0.0`, dataset git commit `50899e92375c0e990048125f6d84124bb676fd6b` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000217.toml`](../../catalog/openneuro-ds000217.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Chanales AJH, Oza A, Favila SE, Kuhl BA. Route Learning. OpenNeuro ds000217 v1.0.0, doi:10.18112/openneuro.ds000217.v1.0.0 (related preprint: http://biorxiv.org/content/early/2017/01/10/099226)

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 939.8 KB |
| standard | 1 | 6.7 MB |
| **total** | **3** | **7.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000217/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000217.toml`](../../catalog/openneuro-ds000217.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 791 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-Exp1s08/anat/sub-Exp1s08_T1w.nii.gz` | standard | 6.7 MB | sform_code 0 with qform_code 1 (geometry only in the quaternion), sagittal PIR storage, scaled int16 (scl_slope 0.0114, scl_inter 372.5), xyzt_units 18 (mm + ms): the classic 'qform only' real T1w. |
| `sub-Exp2s01/anat/sub-Exp2s01_inplaneT1.nii.gz` | smoke | 939.0 KB | Small in-plane T1 (0.9 MB): sform_code 0, PLS storage, float32, oblique (~0.30 rad), xyzt_units 18 (millimetres + milliseconds). |
