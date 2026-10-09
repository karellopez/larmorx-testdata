# openneuro-ds000258

Real big-endian NIfTI files: a 3D T1w and a 4D BOLD. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000258/versions/1.0.1>: "Multi-echo Cambridge" |
| Version | snapshot `1.0.1`, dataset git commit `0f274e6244a246ba7588cab117326fd90aa75fa1` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000258.toml`](../../catalog/openneuro-ds000258.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.1 (included in the collection): `"License": "CC0"`.

## Citation
Power JD, Voon V, Kundu P, Bhogawar S, Bandettini PA, Martin A. Multi-echo Cambridge. OpenNeuro ds000258 v1.0.1, doi:10.18112/openneuro.ds000258.v1.0.1 (https://www.jonathanpower.net/paper-multiecho.html)

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 4 | 1.7 KB |
| standard | 2 | 37.2 MB |
| **total** | **6** | **37.2 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000258/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000258.toml`](../../catalog/openneuro-ds000258.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 579 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-21262/anat/sub-21262_T1w.nii.gz` | standard | 8.8 MB | BIG-endian header and data (>i2), PIL storage, scaled (scl_slope 0.011, scl_inter 360.5), slightly oblique (~0.07 rad). |
| `sub-21262/anat/sub-21262_T1w.json` | smoke | 267 B | BIDS sidecar of sub-21262_T1w.nii.gz. |
| `sub-21262/func/sub-21262_task-rest_echo-4_bold.nii.gz` | standard | 28.3 MB | BIG-endian 4D BOLD (>i2, 64x64x30x239, echo 4 of a multi-echo run), LPS, oblique; dim[6] = dim[7] = 0 where unused dimensions should be 1. |
| `task-rest_bold.json` | smoke | 56 B | BIDS top-level sidecar inherited by sub-21262_task-rest_echo-4_bold.nii.gz. |
| `sub-21262/func/sub-21262_task-rest_echo-4_bold.json` | smoke | 822 B | BIDS sidecar of sub-21262_task-rest_echo-4_bold.nii.gz. |
