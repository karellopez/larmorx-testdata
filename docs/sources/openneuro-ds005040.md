# openneuro-ds005040

Philips PEPOLAR case: gradient-echo EPI blip-up/blip-down references (dir-A/dir-P) with IntendedFor, the BOLD they correct and a strongly scaled Philips T1w. Part of the *PEPOLAR-only fieldmaps* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds005040/versions/1.2.0>: "Political Moralization (PMM)" |
| Version | snapshot `1.2.0`, dataset git commit `0a447e59e8280e5a5b2c7538cc7a26e70d1fbdeb` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds005040.toml`](../../catalog/openneuro-ds005040.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.2.0 (included in the collection): `"License": "CC0"`.

## Citation
Cohen MS, Cao Q, Decety J. Political Moralization (PMM). OpenNeuro ds005040 v1.2.0, doi:10.18112/openneuro.ds005040.v1.2.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). Candidates had to contain opposite-phase-encoding `_epi` fieldmaps with IntendedFor and PhaseEncodingDirection/TotalReadoutTime, no other fieldmap type, and a BOLD target of modest size. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

A second PEPOLAR case from a different vendor (Philips Achieva, dcm2niix) with gradient-echo (not spin-echo) references and dir-A/dir-P labels.


## The data panel
Every file of this collection is in the [data panel](../panel.md) (tag `panel`, 2026-10-24), and this subject has an fMRIPrep 25.2.6 oracle run (`ds005040-sub-002-noreconall`). After the panel's fetch every file was checked again against the snapshot's own content key (git-annex key or git blob id) and every image read to its end (complete); every anatomical image was checked for defacing (`tools/panel-survey/deface_check.py`: mid- and para-sagittal slices, the head's surface from the front and the side at a low threshold).

| File | Defacing | The site may show |
|---|---|---|
| `sub-002/anat/sub-002_T1w.nii.gz` | defaced: the face cut away below the brow; no nose, mouth or eyes | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 6 | 8.8 KB |
| standard | 4 | 24.0 MB |
| **total** | **10** | **24.0 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds005040/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds005040.toml`](../../catalog/openneuro-ds005040.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 262 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-002/fmap/sub-002_dir-A_epi.nii.gz` | standard | 919.2 KB | Philips PEPOLAR gradient-echo EPI (5 volumes, scaled int16 with scl_slope ~48), PhaseEncodingDirection j, TotalReadoutTime 0.0138 s as estimated by dcm2niix for Philips; IntendedFor lists the subject's BOLD runs. Uses dir-A/dir-P labels rather than AP/PA. |
| `sub-002/fmap/sub-002_dir-A_epi.json` | smoke | 2.2 KB | BIDS sidecar of sub-002_dir-A_epi.nii.gz. |
| `sub-002/fmap/sub-002_dir-P_epi.nii.gz` | standard | 910.5 KB | Reversed-blip partner (PhaseEncodingDirection j-). |
| `sub-002/fmap/sub-002_dir-P_epi.json` | smoke | 2.2 KB | BIDS sidecar of sub-002_dir-P_epi.nii.gz. |
| `sub-002/func/sub-002_task-clip_run-1_bold.nii.gz` | standard | 11.6 MB | Philips BOLD (64x64x40x63, scaled int16 with scl_slope ~48, PhaseEncodingDirection j) corrected by the dir-A/dir-P pair. |
| `task-clip_bold.json` | smoke | 61 B | BIDS top-level sidecar inherited by sub-002_task-clip_run-1_bold.nii.gz. |
| `sub-002/func/sub-002_task-clip_run-1_bold.json` | smoke | 2.1 KB | BIDS sidecar of sub-002_task-clip_run-1_bold.nii.gz. |
| `sub-002/anat/sub-002_T1w.nii.gz` | standard | 10.6 MB | Philips T1-TFE T1w (0.85x0.83x0.83 mm) stored as int16 with large Philips scaling (scl_slope 1.697, scl_inter 55592): scaled values never fit the stored integer range. |
| `sub-002/anat/sub-002_T1w.json` | smoke | 1.9 KB | BIDS sidecar of sub-002_T1w.nii.gz. |
