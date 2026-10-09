# openneuro-ds007694

A 4.7 KB NIfTI-2 with complex64 data. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds007694/versions/1.0.2>: "GRACE" |
| Version | snapshot `1.0.2`, dataset git commit `1bc66312c2e8996e25102873d3942f75b1aed966` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds007694.toml`](../../catalog/openneuro-ds007694.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.2 (included in the collection): `"License": "CC0"`.

## Citation
Iseli GC, Coynel D, Schmidt A. GRACE. OpenNeuro ds007694 v1.0.2, doi:10.18112/openneuro.ds007694.v1.0.2. Original publication: doi:10.1016/j.bpsgos.2025.100567

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The dataset's HowToAcknowledge asks users to cite the original publication and, for substantial reuse, to contact the authors. Using one 4.7 KB file as a parser test is not substantial reuse; cite the publication when referring to the data.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 3 | 6.4 KB |
| **total** | **3** | **6.4 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds007694/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds007694.toml`](../../catalog/openneuro-ds007694.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 794 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-GRACE101/mrs/sub-GRACE101_mrsref.nii.gz` | smoke | 4.7 KB | Single-voxel NIfTI-MRS: NIfTI-2, complex64, 1x1x1x512 (spectral axis with pixdim[4] = 0.001 s dwell time), ecode 44 extension, oblique RPI; only 4.7 KB. |
| `sub-GRACE101/mrs/sub-GRACE101_mrsref.json` | smoke | 914 B | BIDS sidecar of sub-GRACE101_mrsref.nii.gz. |
