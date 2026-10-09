# openneuro-ds006736

Clean PEPOLAR case: an opposite-phase-encoding spin-echo EPI pair (the only fieldmap type in the dataset) with IntendedFor, the BOLD it corrects and the T1w. Part of the *PEPOLAR-only fieldmaps* selection: see [`README.md`](README.md) for how these were found.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds006736/versions/1.0.0>: "CS_fmri" |
| Version | snapshot `1.0.0`, dataset git commit `bb3c4808d71c7b21e9c38807652f679615165756` |
| URLs | Snapshot-pinned: S3 object versions (`?versionId=`) for annexed files and OpenNeuro's content-addressed object endpoint for git-tracked files, each with an OpenNeuro fallback URL |
| Integrity | SHA-256 in the catalog; annexed files were also checked against the MD5/SHA-256 in their git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds006736.toml`](../../catalog/openneuro-ds006736.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (included in the collection): `"License": "CC0"`.

## Citation
Shen X, Gurguryam L, Chen H, Dimsdale-Zucker H, Ballard IC. CS_fmri. OpenNeuro ds006736 v1.0.0, doi:10.18112/openneuro.ds006736.v1.0.0

## Selection
Chosen by a survey of public OpenNeuro datasets (dataset listings via the GraphQL API; 9,702 NIfTI headers probed with HTTP range requests across 1,152 datasets; licences read from each snapshot's `dataset_description.json`). Candidates had to contain opposite-phase-encoding `_epi` fieldmaps with IntendedFor and PhaseEncodingDirection/TotalReadoutTime, no other fieldmap type, and a BOLD target of modest size. Only the listed files are taken, plus `dataset_description.json` and the images' sidecars (including inherited top-level ones).

The dataset contains no fieldmap type other than these `_epi` pairs, so it is a clean 'PEPOLAR only' case, unlike [ds001600](openneuro-ds001600.md) whose AP/PA pair has mismatched geometry.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 7 | 569.0 KB |
| standard | 2 | 36.2 MB |
| **total** | **9** | **36.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds006736/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds006736.toml`](../../catalog/openneuro-ds006736.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 430 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-004/fmap/sub-004_dir-AP_epi.nii.gz` | smoke | 280.1 KB | PEPOLAR spin-echo EPI, PhaseEncodingDirection j- (AP), TotalReadoutTime 0.0246 s, same grid and readout as the BOLD; IntendedFor lists all six BOLD runs of the subject. |
| `sub-004/fmap/sub-004_dir-AP_epi.json` | smoke | 3.2 KB | BIDS sidecar of sub-004_dir-AP_epi.nii.gz. |
| `sub-004/fmap/sub-004_dir-PA_epi.nii.gz` | smoke | 276.4 KB | PEPOLAR spin-echo EPI with the reversed blip, PhaseEncodingDirection j (PA): with dir-AP it forms a clean TOPUP-style pair. |
| `sub-004/fmap/sub-004_dir-PA_epi.json` | smoke | 3.2 KB | BIDS sidecar of sub-004_dir-PA_epi.nii.gz. |
| `sub-004/func/sub-004_task-freeRecall_bold.nii.gz` | standard | 18.1 MB | Target BOLD of the PEPOLAR pair (74x64x58x69 on the same grid as the epi pair; the subject's shortest run; multiband 2, PhaseEncodingDirection j-, TotalReadoutTime 0.0246 s). |
| `sub-004/func/sub-004_task-freeRecall_bold.json` | smoke | 3.3 KB | BIDS sidecar of sub-004_task-freeRecall_bold.nii.gz. |
| `sub-004/anat/sub-004_T1w.nii.gz` | standard | 18.1 MB | The subject's 0.8 mm MPRAGE T1w. |
| `sub-004/anat/sub-004_T1w.json` | smoke | 2.4 KB | BIDS sidecar of sub-004_T1w.nii.gz. |
