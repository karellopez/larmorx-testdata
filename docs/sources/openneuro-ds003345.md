# openneuro-ds003345

A GE BOLD whose TR is stored in milliseconds. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003345/versions/1.0.2>: "PenaltyKik.02" |
| Version | snapshot `1.0.2`, dataset git commit `667a0c7791a720879ceb78f4f970633f5c3b294f` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003345.toml`](../../catalog/openneuro-ds003345.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.2 (included in the collection): `"License": "CC0"`.

## Citation
McDonald K, Broderick W, Huettel S, Pearson J. PenaltyKik.02. OpenNeuro ds003345 v1.0.2, doi:10.18112/openneuro.ds003345.v1.0.2; see McDonald et al. (2019) Nature Communications and McDonald et al. (2020) Social Cognitive and Affective Neuroscience 15(4):383.

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 3.0 KB |
| standard | 1 | 41.8 MB |
| **total** | **3** | **41.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003345/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003345.toml`](../../catalog/openneuro-ds003345.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.5 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-22973/func/sub-22973_task-PenaltyKik_run-02_bold.nii.gz` | standard | 41.8 MB | TR stored in milliseconds: xyzt_units 18 (mm + ms) and pixdim[4] = 2000, while the sidecar says RepetitionTime 2.0 s; LPS; GE. |
| `sub-22973/func/sub-22973_task-PenaltyKik_run-02_bold.json` | smoke | 1.5 KB | BIDS sidecar of sub-22973_task-PenaltyKik_run-02_bold.nii.gz. |
