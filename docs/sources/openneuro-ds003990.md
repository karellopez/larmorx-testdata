# openneuro-ds003990

A placeholder qform (identity) next to the real geometry in the sform. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003990/versions/1.0.3>: "Fast Event-Related Mapping of Population Fingertip Tuning Properties in Human Sensorimotor Cortex at 7T" |
| Version | snapshot `1.0.3`, dataset git commit `565e9d14d228fe85d9c4627aa319124eebb1356c` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003990.toml`](../../catalog/openneuro-ds003990.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.3 (included in the collection): `"License": "CC0"`.

## Citation
Khalife S, Francis ST, Schluppeck D, Sanchez-Panchuelo R-M, Besle J (2022). Fast Event-Related Mapping of Population Fingertip Tuning Properties in Human Sensorimotor Cortex at 7T. eNeuro 9. doi:10.1523/ENEURO.0069-22.2022. Dataset: OpenNeuro ds003990 v1.0.3

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 1.6 KB |
| standard | 1 | 1.8 MB |
| **total** | **3** | **1.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003990/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003990.toml`](../../catalog/openneuro-ds003990.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.0 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-05/ses-02/anat/sub-05_ses-02_part-phase_T2starw.nii.gz` | standard | 1.8 MB | qform_code 1 but the qform is a bare identity (RAS, zero offsets) while sform_code 1 holds the real oblique LAS geometry: a left-right flip plus ~120 mm shift between the two. Also float32 768x768x4 at 0.25x0.25x1.5 mm (7 T phase image) and pixdim[4] = 287000 on a 3D image. |
| `T2starw.json` | smoke | 529 B | BIDS top-level sidecar inherited by sub-05_ses-02_part-phase_T2starw.nii.gz. |
