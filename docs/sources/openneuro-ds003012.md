# openneuro-ds003012

int32 data type in a real file. Part of the *NIfTI header edge cases* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003012/versions/1.0.4>: "action-in-auctions" |
| Version | snapshot `1.0.4`, dataset git commit `2dcbca21214df7ec0d26bca8a11ec740195fb570` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003012.toml`](../../catalog/openneuro-ds003012.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.4 (included in the collection): `"License": "CC0"`.

## Citation
Martinez-Saito M, Konovalov R, Piradov MA, Shestakova A, Gutkin B, Klucharev V (2019). Action in auctions: neural and computational mechanisms of bidding behaviour. European Journal of Neuroscience 50(8):3327-3348. doi:10.1111/ejn.14492. Dataset: OpenNeuro ds003012 v1.0.4

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). This dataset gave the smallest clean real example found of the property described above. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The magnitude image was written by FSL 6.0.1 from the authors' own acquisition; it is the dataset's CC0 data, not FSL-distributed data.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 246.9 KB |
| **total** | **2** | **246.9 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003012/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003012.toml`](../../catalog/openneuro-ds003012.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 619 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-01/fmap/sub-01_magnitude1.nii.gz` | smoke | 246.3 KB | Fieldmap magnitude stored as int32 (written by FSL 6.0.1 from the authors' data), 64x64x36, strongly oblique (~0.59 rad); 0.25 MB. |
