# openneuro-ds000002

An image with no orientation at all (qform_code = sform_code = 0). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000002/versions/00002>: "Classification learning" |
| Version | snapshot `00002`, dataset git commit `eeb195ca5065e926b08d87aa16ff0eb22be46ed3` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **PDDL-1.0** |
| Catalog | [`catalog/openneuro-ds000002.toml`](../../catalog/openneuro-ds000002.toml) |

## Licence evidence
`dataset_description.json` of snapshot 00002 (included in the collection) states: "This dataset is made available under the Public Domain Dedication and License v1.0, whose full text can be found at http://www.opendatacommons.org/licenses/pddl/1.0/. We hope that all users will follo…" (the Open Data Commons Public Domain Dedication and License v1.0).

## Citation
Aron AR, Gluck MA, Poldrack RA (2006). Long-term test-retest reliability of functional MRI in a classification learning task. NeuroImage 29(3):1000-1006. Dataset: OpenNeuro ds000002 (OpenfMRI), snapshot 00002.

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

OpenfMRI-era licence text (PDDL v1.0); the ODC Attribution/Share-Alike norms and the acknowledgement request in that text are explicitly not legally binding.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 487.5 KB |
| **total** | **2** | **487.5 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000002/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000002.toml`](../../catalog/openneuro-ds000002.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 805 B | BIDS dataset description; its License field (This dataset is made available under the Public Domain Dedic...) is the licence evidence. |
| `sub-01/anat/sub-01_inplaneT2.nii.gz` | smoke | 486.7 KB | BOTH qform_code and sform_code are 0: no orientation information (NIfTI 'method 1'), so readers must fall back to a pixdim-only affine; raw scl_slope 0; FSL4.0-written. |
