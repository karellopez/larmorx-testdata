# openneuro-ds000122

A brain BOLD whose qform quaternion nibabel rejects. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000122/versions/00001>: "Task-related concurrent but opposite modulations of overlapping functional networks as revealed by spatial ICA" |
| Version | snapshot `00001`, dataset git commit `24743366f3e10684748588f7aea2a9e2c87062fe` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **PDDL-1.0** |
| Catalog | [`catalog/openneuro-ds000122.toml`](../../catalog/openneuro-ds000122.toml) |

## Licence evidence
`dataset_description.json` of snapshot 00001 (included in the collection) states: "This dataset is made available under the Public Domain Dedication and License v1.0, whose full text can be found at http://www.opendatacommons.org/licenses/pddl/1.0/. We hope that all users will follo…" (the Open Data Commons Public Domain Dedication and License v1.0).

## Citation
Xu J, Zhang S, Calhoun VD, Monterosso J, Potenza MN (2013). Task-related concurrent but opposite modulations of overlapping functional networks as revealed by spatial ICA. NeuroImage 79:62-71. Dataset: OpenNeuro ds000122 (OpenfMRI), snapshot 00001.

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

OpenfMRI-era licence text (PDDL v1.0), as for ds000002. ds005143 provides a tiny file with the same quaternion problem; this one is a whole-brain BOLD so the failure is exercised on realistic data.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 1.8 KB |
| standard | 1 | 33.7 MB |
| **total** | **3** | **33.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000122/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000122.toml`](../../catalog/openneuro-ds000122.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 960 B | BIDS dataset description; its License field (This dataset is made available under the Public Domain Dedic...) is the licence evidence. |
| `sub-17/func/sub-17_task-visualattentiontask_run-01_bold.nii.gz` | standard | 33.7 MB | Whole-brain BOLD with a non-normalised qform quaternion (\|q\|^2 = 1 + 8.5e-7; nibabel get_qform() raises), qform_code 1 / sform_code 2, oblique. |
| `task-visualattentiontask_bold.json` | smoke | 886 B | BIDS top-level sidecar inherited by sub-17_task-visualattentiontask_run-01_bold.nii.gz. |
