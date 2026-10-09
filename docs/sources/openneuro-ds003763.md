# openneuro-ds003763

A truncated gzip stream as published (negative test). Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003763/versions/1.0.5>: "Interoception during aging: The heartbeat detection task" |
| Version | snapshot `1.0.5`, dataset git commit `db103488b6118e6331c650e15fb77e0d43c9e0b0` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003763.toml`](../../catalog/openneuro-ds003763.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.5 (included in the collection): `"License": "CC0"`.

## Citation
Dobrushina OR, Arina GA, Dobrynina LA, et al. (2021). Sensory integration in interoception: Interplay between top-down and bottom-up processing. Cortex. doi:10.1016/j.cortex.2021.08.009. Dataset: OpenNeuro ds003763 v1.0.5, doi:10.18112/openneuro.ds003763.v1.0.5

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The file is truncated *in the published snapshot* (its git-annex key records the 65,536-byte size), not by our download.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 3 | 69.7 KB |
| **total** | **3** | **69.7 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003763/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003763.toml`](../../catalog/openneuro-ds003763.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 2.1 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-16111/func/sub-16111_task-heart_bold.nii.gz` | smoke | 65.5 KB | CORRUPT as published: exactly 65,536 bytes of a gzip stream with no end (decompresses to ~165 KB of a declared 64x64x36x259 int32 series). The header itself is readable (int32; qform and sform translations differ by 25 mm). Negative test for truncated .nii.gz. |
| `sub-16111/func/sub-16111_task-heart_bold.json` | smoke | 2.0 KB | BIDS sidecar of sub-16111_task-heart_bold.nii.gz. |
