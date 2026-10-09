# openneuro-ds000248

sform-only header on FreeSurfer-conformed, scaled uint8 data. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000248/versions/1.2.4>: "" |
| Version | snapshot `1.2.4`, dataset git commit `0a357f1276dbf7fcc3c3fc35f74cb24ffe4a68a8` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000248.toml`](../../catalog/openneuro-ds000248.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.2.4 (included in the collection): `"License": "CC0"`.

## Citation
Gramfort A, Luessi M, Larson E, Engemann D, Strohmeier D, Brodbeck C, Parkkonen L, Hamalainen M (2014). MNE software for processing MEG and EEG data. NeuroImage 86:446-460. doi:10.1016/j.neuroimage.2013.10.027; Gramfort A, et al. (2013). MEG and EEG data analysis with MNE-Python. Front Neurosci 7:267. doi:10.3389/fnins.2013.00267. Dataset: OpenNeuro ds000248 v1.2.4 (MNE 'sample' subject).

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 1.9 KB |
| standard | 1 | 4.3 MB |
| **total** | **3** | **4.3 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000248/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000248.toml`](../../catalog/openneuro-ds000248.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.5 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-01/anat/sub-01_T1w.nii.gz` | standard | 4.3 MB | MNE 'sample' subject T1w: qform_code 0 with sform_code 2 (sform-only geometry), FreeSurfer-conformed 256^3 LIA, uint8 with scl_slope 0.87 (scaling on 8-bit data). |
| `sub-01/anat/sub-01_T1w.json` | smoke | 413 B | BIDS sidecar of sub-01_T1w.nii.gz. |
