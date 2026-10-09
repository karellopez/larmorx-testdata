# openneuro-ds000221

A tiny big-endian, sform-less uint8 mask. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000221/versions/1.0.0>: "MPI-Leipzig_Mind-Brain-Body" |
| Version | snapshot `1.0.0`, dataset git commit `7b2df1b81bdb37486a700fc99476e75a8c547284` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000221.toml`](../../catalog/openneuro-ds000221.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Babayan A, et al. (2019). A mind-brain-body dataset of MRI, EEG, cognition, emotion, and peripheral physiology in young and old adults. Scientific Data 6:180308. doi:10.1038/sdata.2018.308. Dataset: OpenNeuro ds000221 v1.0.0, doi:10.18112/openneuro.ds000221.v1.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 20.3 KB |
| **total** | **2** | **20.3 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000221/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000221.toml`](../../catalog/openneuro-ds000221.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.2 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-010139/ses-02/anat/sub-010139_ses-02_acq-mp2rage_defacemask.nii.gz` | smoke | 19.1 KB | 19 KB defacing mask with a BIG-endian header (uint8 data, so only header byte order matters), sform_code 0: the smallest real big-endian file in the set. |
