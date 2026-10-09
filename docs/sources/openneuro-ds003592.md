# openneuro-ds003592

Older-adult T1w: an 82-year-old's MPRAGE with age-related atrophy. Part of the *age extremes* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003592/versions/1.0.13>: "Neurocognitive aging data release with behavioral, structural, and multi-echo functional MRI measures" |
| Version | snapshot `1.0.13`, dataset git commit `b751b53f4dcc73997bd14a3b07802c0fad8b4192` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003592.toml`](../../catalog/openneuro-ds003592.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.13 (included in the collection): `"License": "CC0"`.

## Citation
Spreng RN, Setton R, Alter U, Cassidy BN, Darboh B, DuPre E, Kantarovich K, Lockrow AW, Mwilambwe-Tshilobo L, Luh W-M, Kundu P, Turner GR. Neurocognitive aging data release with behavioral, structural, and multi-echo functional MRI measures. OpenNeuro ds003592 v1.0.13, doi:10.18112/openneuro.ds003592.v1.0.13

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). Candidates were ranked by participant age (participants.tsv) and image size, and the mid-slices of every candidate were inspected visually. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

sub-197 (83-year-old man, Ithaca site; PIR storage with an AFNI extension) is a documented alternate. The 66-byte `T1w.json` sidecar is deduplicated by OpenNeuro: its content-addressed URL carries another subject's file name, but the bytes are the same.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 3 | 8.8 KB |
| standard | 1 | 9.4 MB |
| **total** | **4** | **9.4 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003592/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003592.toml`](../../catalog/openneuro-ds003592.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 606 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `participants.tsv` | smoke | 8.1 KB | Participants table (age, sex, age group, site): the evidence for the subject's age. |
| `sub-280/ses-1/anat/sub-280_ses-1_T1w.nii.gz` | standard | 9.4 MB | Older-adult T1w of an 82-year-old woman (participants.tsv; Toronto site): MPRAGE 1 mm (192x256x256, RAS, AFNI header extension ecode 4 so vox_offset is 1008), with visible atrophy and enlarged ventricles that stress segmentation and template registration. |
| `sub-280/ses-1/anat/sub-280_ses-1_T1w.json` | smoke | 66 B | BIDS sidecar of sub-280_ses-1_T1w.nii.gz. |
