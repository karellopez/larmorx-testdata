# openneuro-ds003592

Older-adult T1w, multi-echo BOLD and FLAIR: an 82-year-old's MPRAGE with age-related atrophy and, since the [data panel](../panel.md) (2026-10-24), her first session's three-echo rest run and a 0.42 × 0.42 × 3 mm FLAIR. Part of the *age extremes* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003592/versions/1.0.13>: "Neurocognitive aging data release with behavioral, structural, and multi-echo functional MRI measures" |
| Version | snapshot `1.0.13`, dataset git commit `b751b53f4dcc73997bd14a3b07802c0fad8b4192` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09; the panel's additions 2026-10-24 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003592.toml`](../../catalog/openneuro-ds003592.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.13 (included in the collection): `"License": "CC0"`.

## Citation
Spreng RN, Setton R, Alter U, Cassidy BN, Darboh B, DuPre E, Kantarovich K, Lockrow AW, Mwilambwe-Tshilobo L, Luh W-M, Kundu P, Turner GR. Neurocognitive aging data release with behavioral, structural, and multi-echo functional MRI measures. OpenNeuro ds003592 v1.0.13, doi:10.18112/openneuro.ds003592.v1.0.13

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). Candidates were ranked by participant age (participants.tsv) and image size, and the mid-slices of every candidate were inspected visually. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

sub-197 (83-year-old man, Ithaca site; PIR storage with an AFNI extension) is a documented alternate. The 66-byte `T1w.json` sidecar is deduplicated by OpenNeuro: its content-addressed URL carries another subject's file name, but the bytes are the same.


## The data panel (2026-10-24)
The panel adds session 1's three echoes of the rest run and the FLAIR, with their sidecars; every file of the collection is tagged `panel`, and the subject has an fMRIPrep 25.2.6 oracle run (`ds003592-sub-280-noreconall`). Every file was checked against the snapshot's content key (git-annex key or git blob id; four of the sidecars are deduplicated by OpenNeuro under another subject's object, so the snapshot's URL comes first) and every image read to its end (complete).

- **Scanner:** the sidecars record no manufacturer, field strength or phase encoding. sub-280 is from site 2 (`participants.tsv`), York University's **3 T Siemens TimTrio** with a 32-channel coil, by the data descriptor (Spreng et al., Scientific Data 2022, doi:10.1038/s41597-022-01231-7: "a 3T GE Discovery MR750 … at the Cornell Magnetic Resonance Imaging Facility or … a 3T Siemens TimTrio … at the York University Neuroimaging Center"; the site-2 T1w parameters, TR 1900 ms, TE 2.52 ms, match this T1w's sidecar).
- **BOLD:** three echoes (TE 14, 29.96 and 45.92 ms) of 64 × 64 × 43 × 200, 3.375 × 3.375 × 3 mm, int16, TR 3 s, 43 slices interleaved (slice 0 first) within 2.94 s; without `PhaseEncodingDirection` no susceptibility correction of any kind is possible.
- **FLAIR:** 384 × 512 × 44 at 0.42 × 0.42 × 3 mm, int16, TR 12 s, TE 95 ms.
- **T1w:** its header extension (ecode 4) records BioImage Suite's `defaceImage` (2021-01-26).

| File | Defacing | The site may show |
|---|---|---|
| `sub-280/ses-1/anat/sub-280_ses-1_T1w.nii.gz` | defaced with BioImage Suite's defaceImage: the face cut away below the brow | the head |
| `sub-280/ses-1/anat/sub-280_ses-1_FLAIR.nii.gz` | 44 axial slices of 3 mm that end at the brow: no face in the field of view | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 7 | 11.1 KB |
| standard | 1 | 9.4 MB |
| full | 4 | 129.4 MB |
| **total** | **12** | **138.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003592/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003592.toml`](../../catalog/openneuro-ds003592.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 606 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `participants.tsv` | smoke | 8.1 KB | Participants table (age, sex, age group, site): the evidence for the subject's age. |
| `sub-280/ses-1/anat/sub-280_ses-1_T1w.nii.gz` | standard | 9.4 MB | Older-adult T1w of an 82-year-old woman (participants.tsv; Toronto site): MPRAGE 1 mm (192x256x256, RAS, AFNI header extension ecode 4 so vox_offset is 1008), with visible atrophy and enlarged ventricles that stress segmentation and template registration. |
| `sub-280/ses-1/anat/sub-280_ses-1_T1w.json` | smoke | 66 B | BIDS sidecar of sub-280_ses-1_T1w.nii.gz. |
| `sub-280/ses-1/func/sub-280_ses-1_task-rest_echo-1_bold.nii.gz` | full | 43.4 MB | Multi-echo rest BOLD of the 82-year-old already in the collection, echo 1 (TE 14 ms), TR 3 s, 43 slices interleaved, 200 volumes (site 2). |
| `sub-280/ses-1/func/sub-280_ses-1_task-rest_echo-1_bold.json` | smoke | 776 B | BIDS sidecar (no Manufacturer or field-strength fields). |
| `sub-280/ses-1/func/sub-280_ses-1_task-rest_echo-2_bold.nii.gz` | full | 39.9 MB | Echo 2 (TE 29.96 ms). |
| `sub-280/ses-1/func/sub-280_ses-1_task-rest_echo-2_bold.json` | smoke | 734 B | BIDS sidecar. |
| `sub-280/ses-1/func/sub-280_ses-1_task-rest_echo-3_bold.nii.gz` | full | 37.8 MB | Echo 3 (TE 45.92 ms). |
| `sub-280/ses-1/func/sub-280_ses-1_task-rest_echo-3_bold.json` | smoke | 747 B | BIDS sidecar. |
| `sub-280/ses-1/anat/sub-280_ses-1_FLAIR.nii.gz` | full | 8.3 MB | T2-FLAIR, 0.8x0.8x3 mm (strongly anisotropic), age-related white-matter changes likely. |
| `sub-280/ses-1/anat/sub-280_ses-1_FLAIR.json` | smoke | 65 B | BIDS sidecar. |
