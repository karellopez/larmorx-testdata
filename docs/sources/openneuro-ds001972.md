# openneuro-ds001972

A coronal-like LIP slab, ~43 degrees oblique, stored as 4D with one volume. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds001972/versions/1.0.3>: "SVNDL anatomical data" |
| Version | snapshot `1.0.3`, dataset git commit `8146bd33f872fefb0e066e7ce68cd8412c137fdf` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds001972.toml`](../../catalog/openneuro-ds001972.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.3 (included in the collection): `"License": "CC0"`.

## Citation
Kohler PJ, Norcia AM. SVNDL anatomical data. OpenNeuro ds001972 v1.0.3, doi:10.18112/openneuro.ds001972.v1.0.3; see Kohler PJ, Cottereau BR, Norcia AM (2019). Scientific Reports, doi:10.1038/s41598-019-45036-y

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 711 B |
| standard | 1 | 2.1 MB |
| **total** | **2** | **2.1 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds001972/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds001972.toml`](../../catalog/openneuro-ds001972.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 711 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-0018/ses-01/anat/sub-0018_ses-01_run-01_inplaneT1.nii.gz` | standard | 2.1 MB | LIP storage (coronal-like slab), obliquity ~0.75 rad, and dim[0] = 4 with a singleton 4th dimension (256x256x28x1) for a 3D anatomical. |
