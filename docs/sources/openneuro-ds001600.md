# openneuro-ds001600

"Example Fieldmaps": one subject scanned on a Siemens Prisma with every Siemens fieldmap flavour that BIDS and SDCFlows support. It is the reference input for susceptibility-distortion-correction (SDC) tests. The fieldmaps are:
- **Phase difference:** `acq-v4`, two magnitudes and one `phasediff`.
- **Two-phase:** `acq-v1` and `acq-v2`, each with `magnitude1`/`magnitude2` and `phase1`/`phase2`.
- **PEPOLAR pair:** `dir-AP` and `dir-PA`, both `_epi`.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds001600/versions/1.0.0> |
| Version | snapshot `1.0.0`, dataset git commit `b36f484f8def727a929b366691bafbb41f8aab8c` (the only snapshot) |
| URLs | S3 object versions pinned to the snapshot, with OpenNeuro object endpoints as fallback (same scheme as [ds000005](openneuro-ds000005.md)) |
| Integrity | SHA-256 in the catalog; annexed files also checked against their git-annex MD5 |
| Retrieved | 2026-10-09 |
| Licence | **CC-BY-SA** (Creative Commons Attribution-ShareAlike, version not stated) |
| Catalog | [`catalog/openneuro-ds001600.toml`](../../catalog/openneuro-ds001600.toml) |

## Licence evidence
`dataset_description.json` in snapshot 1.0.0 says `"License": "CC-BY-SA"`. The catalog uses the short name `CC-BY-SA` because the string gives no version.

This licence allows redistribution and use, including in tests, with two conditions:
- **Attribution.** Cite the authors as below.
- **ShareAlike.** Applies only to adapted material that is *distributed*, such as files derived from these images and published. The catalog itself only points to the upstream files.

Two related facts:
- OpenNeuro's platform terms make CC0 the default for uploaded datasets, but this dataset's own description declares CC-BY-SA. We follow the stricter statement.
- This dataset was chosen over ds001771, which has direct `fieldmap` images but is CC BY-**NC**-SA 4.0. Non-commercial terms are not acceptable while the project's commercial status (decision D7) is open.

## Citation
Cieslak M, Elliott M, Satterthwaite T. *Example Fieldmaps*. OpenNeuro ds001600, version 1.0.0. <https://openneuro.org/datasets/ds001600/versions/1.0.0>

## Selection
- **Fieldmaps.** Every fieldmap image of `sub-1`, with its sidecar.
- **BOLD runs.** Every BOLD run that a fieldmap's `IntendedFor` points to (`acq-v1`, `acq-v2`, `acq-v4`, `acq-PA`), each with its sidecar.
- **Anatomical.** The T1w.
- **Metadata.** The top-level task JSONs and `dataset_description.json`.
- **Tiers.**
  - The `acq-v4` BOLD is the smoke tier's **small real BOLD**: 5 volumes, 0.75 MB.
  - The phasediff set is also in `smoke`, so a complete phasediff SDC case fits in the smoke tier.
- **Not included.** `acq-AP` BOLD is skipped: no fieldmap targets it, and its bytes are identical to `acq-v4`.

## Real-world properties worth knowing
- **Repeated BOLD bytes.** The dataset reuses one BOLD acquisition: `acq-v1`, `acq-v2`, `acq-v4` and `acq-AP` are the same file under different names. The catalog keeps the duplicates so that every `IntendedFor` resolves inside the BIDS tree.
- **Mismatched PEPOLAR pair.** The pair is **not** a clean blip-up/blip-down acquisition:
  - `dir-AP` is 80×80×60×5 at 3 mm with TR 4 s.
  - `dir-PA` is 64×64×44×5 at 3.75×3.75×4 mm with TR 3 s, with a different TotalReadoutTime.

  An estimator must resample one onto the other. Clean PEPOLAR cases are in [openneuro-ds006736](openneuro-ds006736.md) (Siemens) and [openneuro-ds005040](openneuro-ds005040.md) (Philips).
- **No direct fieldmap.** There is no direct `fieldmap` (Hz) image. [openneuro-ds005752](openneuro-ds005752.md) provides one: a GE scanner B0 map.
- **Phase encoding.** All fieldmaps and BOLD runs carry `PhaseEncodingDirection` (`j` or `j-`). Phase images are int16 with values 0–4095 (Siemens units).
- **T1w scaling.** The T1w uses scaled int16 (scl_slope 0.0121, scl_inter 396.5).


## The data panel
Every file of this collection is in the [data panel](../panel.md) (tag `panel`, 2026-10-24), and this subject has an fMRIPrep 25.2.6 oracle run (`ds001600-sub-1-noreconall`). After the panel's fetch every file was checked again against the snapshot's own content key (git-annex key or git blob id) and every image read to its end (complete); every anatomical image was checked for defacing (`tools/panel-survey/deface_check.py`: mid- and para-sagittal slices, the head's surface from the front and the side at a low threshold). Its licence, CC BY-SA, asks for attribution, and images derived from the dataset that the documentation site shows are adaptations shared under the same licence: the site's evidence prints this dataset's credit line, with the share-alike notice, wherever its data appear (2026-10-24).

| File | Defacing | The site may show |
|---|---|---|
| `sub-1/anat/sub-1_T1w.nii.gz` | defaced: the face cut away below the brow; no nose, mouth or eyes | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 27 | 1.4 MB |
| standard | 14 | 14.8 MB |
| **total** | **41** | **16.2 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds001600/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds001600.toml`](../../catalog/openneuro-ds001600.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 396 B | BIDS dataset description; License field 'CC-BY-SA' (version unspecified) is the licence evidence. |
| `task-rest_acq-PA_bold.json` | smoke | 25 B | Top-level sidecar (TaskName only) inherited by the acq-PA BOLD. |
| `task-rest_acq-v1_bold.json` | smoke | 25 B | Top-level sidecar (TaskName only) inherited by the acq-v1 BOLD. |
| `task-rest_acq-v2_bold.json` | smoke | 25 B | Top-level sidecar (TaskName only) inherited by the acq-v2 BOLD. |
| `task-rest_acq-v4_bold.json` | smoke | 25 B | Top-level sidecar (TaskName only) inherited by the acq-v4 BOLD. |
| `sub-1/anat/sub-1_T1w.nii.gz` | standard | 7.4 MB | Siemens Prisma T1w (176x256x256, 1 mm, sagittal slices stored RAS) with scaled int16 data (scl_slope 0.0121, scl_inter 396.5): anatomical reference for fieldmap/SDC workflows. |
| `sub-1/anat/sub-1_T1w.json` | smoke | 1.5 KB | T1w sidecar (Siemens Prisma_fit, 3 T, EchoTime/RepetitionTime). |
| `sub-1/fmap/sub-1_acq-v4_magnitude1.nii.gz` | smoke | 165.5 KB | Phase-difference fieldmap set (acq-v4): first-echo magnitude (TE 4 ms) of the phase-difference fieldmap. 64x64x44 at 3.75x3.75x4 mm, LAS. |
| `sub-1/fmap/sub-1_acq-v4_magnitude1.json` | smoke | 1.5 KB | Sidecar of acq-v4 magnitude1. |
| `sub-1/fmap/sub-1_acq-v4_magnitude2.nii.gz` | smoke | 153.3 KB | Phase-difference fieldmap set (acq-v4): second-echo magnitude (TE 6.46 ms). 64x64x44 at 3.75x3.75x4 mm, LAS. |
| `sub-1/fmap/sub-1_acq-v4_magnitude2.json` | smoke | 1.5 KB | Sidecar of acq-v4 magnitude2. |
| `sub-1/fmap/sub-1_acq-v4_phasediff.nii.gz` | smoke | 296.1 KB | Phase-difference fieldmap set (acq-v4): phase-difference map (Siemens, int16 scanner units 0..4095 for -pi..pi) with EchoTime1/EchoTime2 and IntendedFor the acq-v4 BOLD: the most common SDC input. 64x64x44 at 3.75x3.75x4 mm, LAS. |
| `sub-1/fmap/sub-1_acq-v4_phasediff.json` | smoke | 1.5 KB | Sidecar of acq-v4 phasediff. |
| `sub-1/fmap/sub-1_acq-v1_magnitude1.nii.gz` | standard | 167.5 KB | Two-phase ('phase1/phase2') fieldmap set acq-v1: magnitude of echo 1; the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v1 BOLD. |
| `sub-1/fmap/sub-1_acq-v1_magnitude1.json` | smoke | 1.5 KB | Sidecar of acq-v1 magnitude1. |
| `sub-1/fmap/sub-1_acq-v1_magnitude2.nii.gz` | standard | 163.0 KB | Two-phase ('phase1/phase2') fieldmap set acq-v1: magnitude of echo 2; the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v1 BOLD. |
| `sub-1/fmap/sub-1_acq-v1_magnitude2.json` | smoke | 1.6 KB | Sidecar of acq-v1 magnitude2. |
| `sub-1/fmap/sub-1_acq-v1_phase1.nii.gz` | standard | 306.7 KB | Two-phase ('phase1/phase2') fieldmap set acq-v1: phase of echo 1 (TE 4 ms); the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v1 BOLD. |
| `sub-1/fmap/sub-1_acq-v1_phase1.json` | smoke | 1.6 KB | Sidecar of acq-v1 phase1. |
| `sub-1/fmap/sub-1_acq-v1_phase2.nii.gz` | standard | 307.8 KB | Two-phase ('phase1/phase2') fieldmap set acq-v1: phase of echo 2 (TE 7.11 ms); the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v1 BOLD. |
| `sub-1/fmap/sub-1_acq-v1_phase2.json` | smoke | 1.6 KB | Sidecar of acq-v1 phase2. |
| `sub-1/fmap/sub-1_acq-v2_magnitude1.nii.gz` | standard | 167.6 KB | Two-phase ('phase1/phase2') fieldmap set acq-v2: magnitude of echo 1; the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v2 BOLD. |
| `sub-1/fmap/sub-1_acq-v2_magnitude1.json` | smoke | 1.5 KB | Sidecar of acq-v2 magnitude1. |
| `sub-1/fmap/sub-1_acq-v2_magnitude2.nii.gz` | standard | 164.5 KB | Two-phase ('phase1/phase2') fieldmap set acq-v2: magnitude of echo 2; the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v2 BOLD. |
| `sub-1/fmap/sub-1_acq-v2_magnitude2.json` | smoke | 1.6 KB | Sidecar of acq-v2 magnitude2. |
| `sub-1/fmap/sub-1_acq-v2_phase1.nii.gz` | standard | 306.6 KB | Two-phase ('phase1/phase2') fieldmap set acq-v2: phase of echo 1 (TE 4 ms); the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v2 BOLD. |
| `sub-1/fmap/sub-1_acq-v2_phase1.json` | smoke | 1.6 KB | Sidecar of acq-v2 phase1. |
| `sub-1/fmap/sub-1_acq-v2_phase2.nii.gz` | standard | 307.4 KB | Two-phase ('phase1/phase2') fieldmap set acq-v2: phase of echo 2 (TE 7.11 ms); the fieldmap is computed from the two phase images and their EchoTimes, IntendedFor the acq-v2 BOLD. |
| `sub-1/fmap/sub-1_acq-v2_phase2.json` | smoke | 1.6 KB | Sidecar of acq-v2 phase2. |
| `sub-1/fmap/sub-1_dir-AP_epi.nii.gz` | standard | 1.7 MB | PEPOLAR spin-echo EPI, PhaseEncodingDirection j- (80x80x60x5, 3 mm, TR 4 s). Quirk: its opposite-direction partner (dir-PA) has a different matrix, voxel size and TR (64x64x44x5, 3.75x3.75x4 mm, TR 3 s), so a PEPOLAR estimator must resample before combining. |
| `sub-1/fmap/sub-1_dir-AP_epi.json` | smoke | 2.2 KB | Sidecar of dir-AP epi (TotalReadoutTime 0.0427 s, IntendedFor the acq-PA BOLD). |
| `sub-1/fmap/sub-1_dir-PA_epi.nii.gz` | standard | 738.6 KB | PEPOLAR EPI with PhaseEncodingDirection j (64x64x44x5): the reversed-blip partner of dir-AP with a mismatched grid. |
| `sub-1/fmap/sub-1_dir-PA_epi.json` | smoke | 2.0 KB | Sidecar of dir-PA epi (TotalReadoutTime 0.0347 s). |
| `sub-1/func/sub-1_task-rest_acq-v4_bold.nii.gz` | smoke | 747.2 KB | The smoke-tier real BOLD: 64x64x44x5 (only 5 volumes, 0.75 MB), 3.75x3.75x4 mm, TR 3 s, LAS, SliceTiming in the sidecar; target of the phasediff fieldmap. Byte-identical to the acq-v1 and acq-v2 BOLDs (the dataset reuses one acquisition for every fieldmap variant). |
| `sub-1/func/sub-1_task-rest_acq-v4_bold.json` | smoke | 2.0 KB | Sidecar of the acq-v4 BOLD (PhaseEncodingDirection j-, TotalReadoutTime, SliceTiming for 44 slices). |
| `sub-1/func/sub-1_task-rest_acq-v1_bold.nii.gz` | standard | 747.2 KB | Target of the acq-v1 two-phase fieldmap (same bytes as acq-v4; kept so IntendedFor resolves inside the BIDS tree). |
| `sub-1/func/sub-1_task-rest_acq-v1_bold.json` | smoke | 2.0 KB | Sidecar of the acq-v1 BOLD. |
| `sub-1/func/sub-1_task-rest_acq-v2_bold.nii.gz` | standard | 747.2 KB | Target of the acq-v2 two-phase fieldmap (same bytes as acq-v4). |
| `sub-1/func/sub-1_task-rest_acq-v2_bold.json` | smoke | 2.0 KB | Sidecar of the acq-v2 BOLD. |
| `sub-1/func/sub-1_task-rest_acq-PA_bold.nii.gz` | standard | 1.7 MB | Target of the PEPOLAR pair: 80x80x60x5, 3 mm, TR 4 s, PhaseEncodingDirection j. |
| `sub-1/func/sub-1_task-rest_acq-PA_bold.json` | smoke | 2.1 KB | Sidecar of the acq-PA BOLD (PhaseEncodingDirection j, TotalReadoutTime 0.0427 s, SliceTiming for 60 slices). |
