# openneuro-ds002207

qform and sform with the same rotation but origins ~72 mm apart. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002207/versions/1.0.0>: "CEREBRuM: a 3T MRI segmentation tool" |
| Version | snapshot `1.0.0`, dataset git commit `6ac2168b6ceb21147a9eb7f4b79471db06311ca1` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds002207.toml`](../../catalog/openneuro-ds002207.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Svanera M, Muckli L. CEREBRuM: a 3T MRI segmentation tool. OpenNeuro ds002207 v1.0.0 (the dataset_description DOI is the placeholder 'mockDOI').

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The `DatasetDOI` field of this dataset is the placeholder 'mockDOI'; cite the OpenNeuro accession number ds002207 instead.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 456 B |
| standard | 1 | 7.7 MB |
| **total** | **2** | **7.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002207/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002207.toml`](../../catalog/openneuro-ds002207.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 456 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-01/anat/sub-01_T1w.nii.gz` | standard | 7.7 MB | qform_code 1 and sform_code 1 with identical rotation but translations differing by ~72 mm in z (and ~2 mm in x); scaled int16; oblique (~0.11 rad). Tests which transform a reader trusts when both are 'valid'. |
