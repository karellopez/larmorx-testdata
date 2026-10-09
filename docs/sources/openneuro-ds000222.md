# openneuro-ds000222

Rare storage orientations (ASR) and extreme obliquity (~43 degrees). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000222/versions/1.0.1>: "Sequential Inference VBM" |
| Version | snapshot `1.0.1`, dataset git commit `cea4ab912aba0d8302d4f20af5e8f994a27efec4` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000222.toml`](../../catalog/openneuro-ds000222.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.1 (included in the collection): `"License": "CC0"`.

## Citation
FitzGerald THB, Haemmerer D, Friston KJ, Li S-C, Dolan RJ (2017). Sequential inference as a mode of cognition and its correlates in fronto-parietal and hippocampal brain regions. PLoS Computational Biology. Dataset: OpenNeuro ds000222 v1.0.1 (OpenfMRI accession ds000222), doi:10.18112/openneuro.ds000222.v1.0.1

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 830 B |
| standard | 2 | 20.3 MB |
| **total** | **4** | **20.3 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000222/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000222.toml`](../../catalog/openneuro-ds000222.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 604 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-3107/anat/sub-3107_T1w.nii.gz` | standard | 10.8 MB | ASR storage orientation (rare: first axis anterior), float32 FreeSurfer-written, oblique (~0.36 rad). |
| `T1w.json` | smoke | 226 B | BIDS top-level sidecar inherited by sub-3107_T1w.nii.gz. |
| `sub-4143/anat/sub-4143_T1w.nii.gz` | standard | 9.5 MB | Extremely oblique T1w (obliquity ~0.75 rad, about 43 degrees) in PIR storage, float32: worst-case obliquity for reorientation and resampling. |
