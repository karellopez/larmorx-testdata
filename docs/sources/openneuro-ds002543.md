# openneuro-ds002543

Philips T1w whose qform and sform differ by axis sign flips. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002543/versions/1.0.1>: "Learning, Inhibitory Control, and Perception" |
| Version | snapshot `1.0.1`, dataset git commit `b31c6bf539715291f6b7ef97ad24d3a018dcd64a` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds002543.toml`](../../catalog/openneuro-ds002543.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.1 (included in the collection): `"License": "CC0"`.

## Citation
Jahfari S, Ridderinkhof KR, Collins AGE, Knapen T, Waldorp LJ, Frank MJ, Theeuwes J. Learning, Inhibitory Control, and Perception. OpenNeuro ds002543 v1.0.1, doi:10.18112/openneuro.ds002543.v1.0.1; see Jahfari et al. (2019) Cerebral Cortex 29(5):1969-1983, doi:10.1093/cercor/bhy076

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 1.1 KB |
| standard | 1 | 5.3 MB |
| **total** | **2** | **5.3 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002543/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002543.toml`](../../catalog/openneuro-ds002543.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.1 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-001/anat/sub-001_T1w.nii.gz` | standard | 5.3 MB | Philips 3D TFE: qform (code 1) reads RPS while sform (code 1) reads LAS, i.e. x and y sign-flipped with the same origin; scaled int16 (scl_slope 0.0058, scl_inter 191.5); oblique (~0.14 rad). |
