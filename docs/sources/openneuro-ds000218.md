# openneuro-ds000218

qform and sform both valid (codes 1/1) but describing different orientations. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000218/versions/00002>: "Flavour Pleasantness (Oral Nutritional Supplements)" |
| Version | snapshot `00002`, dataset git commit `94ba03afa8c9baf650c9244616ff386720b3d90f` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000218.toml`](../../catalog/openneuro-ds000218.toml) |

## Licence evidence
`dataset_description.json` of snapshot 00002 (included in the collection): `"License": "CC0"`.

## Citation
Dalenberg JR, Weitkamp L, Renken RJ, Nanetti L, ter Horst GJ. Flavour Pleasantness (Oral Nutritional Supplements). OpenNeuro ds000218 (OpenfMRI), snapshot 00002.

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 543 B |
| standard | 1 | 5.1 MB |
| **total** | **3** | **5.1 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000218/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000218.toml`](../../catalog/openneuro-ds000218.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 332 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-22/anat/sub-22_T1w.nii.gz` | standard | 5.1 MB | qform_code 1 and sform_code 1 that DISAGREE: the qform reads ASL, the sform LAS (same translation, permuted rotation columns); float32, oblique (~0.16 rad). A reader preferring the qform sees a different anatomy orientation than one preferring the sform. |
| `sub-22/anat/sub-22_T1w.json` | smoke | 211 B | BIDS sidecar of sub-22_T1w.nii.gz. |
