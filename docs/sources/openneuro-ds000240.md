# openneuro-ds000240

A 4D series without a time step in the header (pixdim[4] = 0). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000240/versions/2.0.0>: "Resting State Perfusion in Healthy Aging" |
| Version | snapshot `2.0.0`, dataset git commit `6159260a20d5258d196bd2846b811f6b2d2d2a06` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000240.toml`](../../catalog/openneuro-ds000240.toml) |

## Licence evidence
`dataset_description.json` of snapshot 2.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Galiano A, Garcia de Eulate R, Vidorreta M, Recio M, Riverol M, Zubieta JL, Fernandez-Seara MA. Resting State Perfusion in Healthy Aging. OpenNeuro ds000240 v2.0.0, doi:10.18112/openneuro.ds000240.v2.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 5.6 KB |
| standard | 1 | 8.5 MB |
| **total** | **3** | **8.5 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000240/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000240.toml`](../../catalog/openneuro-ds000240.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 474 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-01/perf/sub-01_asl.nii.gz` | standard | 8.5 MB | 4D ASL series (64x57x16x110) with pixdim[4] = 0 (no TR in the header), scaled int16. |
| `sub-01/perf/sub-01_asl.json` | smoke | 5.1 KB | BIDS sidecar of sub-01_asl.nii.gz. |
