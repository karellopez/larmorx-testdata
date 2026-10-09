# openneuro-ds002711

Uncompressed GE FLAIR with qform-only geometry. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002711/versions/1.1.0>: "Smiley" |
| Version | snapshot `1.1.0`, dataset git commit `39b77c979b99597d5b7c2b161cf414e3eac8a74d` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds002711.toml`](../../catalog/openneuro-ds002711.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.1.0 (included in the collection): `"License": "CC0"`.

## Citation
Chatzichristos C, Morante M, Andreadis N, Kofidis E, Kopsinis Y, Theodoridis S (2020). Emojis influence autobiographical memory retrieval from reading words: An fMRI-based study. PLoS One. Dataset: OpenNeuro ds002711 v1.1.0, doi:10.18112/openneuro.ds002711.v1.1.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 1 | 1.4 KB |
| standard | 1 | 15.7 MB |
| **total** | **2** | **15.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002711/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002711.toml`](../../catalog/openneuro-ds002711.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.4 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-14/anat/sub-14_T2w.nii` | standard | 15.7 MB | Uncompressed .nii from a GE scanner ('T2 FLAIR_FS ARC 3mm', 512x512x30), sform_code 0 (qform only), slightly oblique (~0.07 rad). |
