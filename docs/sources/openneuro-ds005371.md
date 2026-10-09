# openneuro-ds005371

NIfTI-2 with complex128 data, 7 dimensions and a NIfTI-MRS extension. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds005371/versions/2.3.3>: "Test-retest reliability of multi-metabolite edited MRS at 3T using PRESS and sLASER" |
| Version | snapshot `2.3.3`, dataset git commit `7187f832f0a5700b45a1191d8eb737838e5c49a7` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds005371.toml`](../../catalog/openneuro-ds005371.toml) |

## Licence evidence
`dataset_description.json` of snapshot 2.3.3 (included in the collection): `"License": "CC0"`.

## Citation
Archibald J, Bouchard AE, Noeske R, Shungu DC, Mikkelsen M (2025). Test-retest reliability of multi-metabolite edited MRS at 3T using PRESS and sLASER. Magnetic Resonance in Medicine. doi:10.1002/mrm.70161. Dataset: OpenNeuro ds005371 v2.3.3, doi:10.18112/openneuro.ds005371.v2.3.3

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 1.8 KB |
| standard | 1 | 3.7 MB |
| **total** | **3** | **3.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds005371/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds005371.toml`](../../catalog/openneuro-ds005371.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.0 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-07/ses-02/mrs/sub-07_ses-02_acq-megaslaser_mrsref.nii.gz` | standard | 3.7 MB | NIfTI-MRS reference scan: NIfTI-2 (540-byte header), complex128, dim[0] = 7 (1x1x1x4096x32x2x2), header extension ecode 44 (NIfTI-MRS JSON), LPI. |
| `sub-07/ses-02/mrs/sub-07_ses-02_acq-megaslaser_mrsref.json` | smoke | 805 B | BIDS sidecar of sub-07_ses-02_acq-megaslaser_mrsref.nii.gz. |
