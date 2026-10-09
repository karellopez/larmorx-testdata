# openneuro-ds000241

Extreme scaling (scl_slope 31, scl_inter ~1e6) on int16 data. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000241/versions/00002>: "AK6" |
| Version | snapshot `00002`, dataset git commit `93552cfea6b832b737c5db1d89814ecb2d217c8d` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000241.toml`](../../catalog/openneuro-ds000241.toml) |

## Licence evidence
`dataset_description.json` of snapshot 00002 (included in the collection): `"License": "CC0"`.

## Citation
Connolly AC, Guntupalli JS, Gors J, Hanke M, Halchenko YO, Wu Y-C, Abdi H, Haxby JV (2012). The Representation of Biological Classes in the Human Brain. Journal of Neuroscience 32(8):2608-2618. This data was obtained from the OpenfMRI database; its accession number is ds000241 (OpenNeuro snapshot 00002).

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 1.3 KB |
| standard | 1 | 5.9 MB |
| **total** | **2** | **5.9 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000241/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000241.toml`](../../catalog/openneuro-ds000241.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.3 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-08/anat/sub-08_T1w.nii.gz` | standard | 5.9 MB | Extreme scaling on int16: scl_slope 31.44 and scl_inter 1.03e6 (scaled values around 1e6, beyond float32 integer precision); PSR storage. |
