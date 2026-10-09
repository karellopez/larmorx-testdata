# openneuro-ds000210

Multi-echo BOLD with three echoes, from the dataset fMRIPrep's CI uses to test its multi-echo path. fMRIPrep's CircleCI runs subject 02, `task-cuedSGT`, `run-01`, with `--me-output-echos`; this collection mirrors that choice at full resolution.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000210/versions/00002> |
| Version | snapshot `00002`, dataset git commit `a6218349546d3ed007e9bf86c4a4c9c43cb9d938` |
| URLs | S3 object versions pinned to the snapshot, with OpenNeuro object endpoints as fallback (same scheme as [ds000005](openneuro-ds000005.md)) |
| Integrity | SHA-256 in the catalog; annexed files also checked against their git-annex MD5 |
| Retrieved | 2026-10-09 |
| Licence | **PDDL-1.0** |
| Catalog | [`catalog/openneuro-ds000210.toml`](../../catalog/openneuro-ds000210.toml) |

## Licence evidence
`dataset_description.json` in snapshot 00002 says `"License": "PDDL"`, which is the Open Data Commons Public Domain Dedication and License. The text gives no version; v1.0 is the only one published.

## Citation
DuPre E, Luh W-M, Spreng RN (2016). Multi-echo fMRI replication sample of autobiographical memory, prospection and theory of mind reasoning tasks. *Scientific Data* 3:160116. doi:10.1038/sdata.2016.116

## Selection
- **Subject 02.** It is fMRIPrep's CI subject.
  - Its T1w goes in `standard`.
  - The three echoes of `task-cuedSGT_run-01` go in `standard`.
  - The three echoes of the resting-state run go in `full`.
- **Metadata comes only from inheritance.** There are no per-image sidecars. EchoTime, RepetitionTime and SliceTiming come only from the top-level `task-*_echo-<n>_bold.json` and `T1w.json`, all of which are included.
- **No PhaseEncodingDirection.** No sidecar has `PhaseEncodingDirection`. fMRIPrep's CI injects one before running SyN-SDC.
- **Not included.** The physiological recordings and `events.tsv` are not needed for preprocessing.

## Real-world properties worth knowing
- **The T1w has two quirks.**
  - It is stored as **float64** with a trailing singleton fourth dimension, 256×256×176×1. Its `descrip` is "FreeSurfer matlab".
  - It uses sagittal **PIR** storage order.
- **BOLD storage.** The BOLD is stored **LPS** (qfac +1), slightly oblique (~0.07 rad), with scl_slope = 0 ("no scaling"). It carries an **AFNI header extension** (ecode 4, an XML block of about 6–7 kB) that pushes vox_offset to 6368–7360 bytes. That makes it a real test of parsing extensions and honouring vox_offset.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 8 | 3.6 KB |
| standard | 4 | 120.5 MB |
| full | 3 | 184.3 MB |
| **total** | **15** | **304.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000210/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000210.toml`](../../catalog/openneuro-ds000210.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 223 B | BIDS dataset description; License field 'PDDL' is the licence evidence for this collection. |
| `T1w.json` | smoke | 77 B | Top-level T1w sidecar (EchoTime, RepetitionTime, FlipAngle) inherited by every subject's T1w: BIDS inheritance for anatomical metadata. |
| `task-cuedSGT_echo-1_bold.json` | smoke | 486 B | Top-level sidecar for echo 1 of the cuedSGT task (EchoTime 13 ms, TR 2 s, SliceTiming): multi-echo metadata comes only from inheritance in this dataset (no per-run sidecars and no PhaseEncodingDirection). |
| `task-cuedSGT_echo-2_bold.json` | smoke | 486 B | Top-level sidecar for echo 2 of the cuedSGT task (EchoTime 27 ms, TR 2 s, SliceTiming): multi-echo metadata comes only from inheritance in this dataset (no per-run sidecars and no PhaseEncodingDirection). |
| `task-cuedSGT_echo-3_bold.json` | smoke | 485 B | Top-level sidecar for echo 3 of the cuedSGT task (EchoTime 43 ms, TR 2 s, SliceTiming): multi-echo metadata comes only from inheritance in this dataset (no per-run sidecars and no PhaseEncodingDirection). |
| `task-rest_echo-1_bold.json` | smoke | 626 B | Top-level sidecar for echo 1 of the resting-state run (EchoTime 13.7 ms, TR 3 s). |
| `task-rest_echo-2_bold.json` | smoke | 624 B | Top-level sidecar for echo 2 of the resting-state run (EchoTime 30 ms, TR 3 s). |
| `task-rest_echo-3_bold.json` | smoke | 624 B | Top-level sidecar for echo 3 of the resting-state run (EchoTime 47 ms, TR 3 s). |
| `sub-02/anat/sub-02_T1w.nii.gz` | standard | 12.6 MB | T1w of fMRIPrep's ds000210 CI subject (sub-02). Real-world quirks: stored as float64 with a trailing singleton 4th dimension (256x256x176x1, pixdim[4] 0, xyzt_units 18 = mm + ms, written by 'FreeSurfer matlab'), sagittal PIR storage order, 1 mm isotropic. |
| `sub-02/func/sub-02_task-cuedSGT_run-01_echo-1_bold.nii.gz` | standard | 38.4 MB | Multi-echo BOLD, echo 1 (TE 13 ms) of the run fMRIPrep's CI preprocesses (sub-02 task-cuedSGT run-01): 64x64x33x260, 3.75x3.75x3.8 mm, TR 2 s, LPS storage, slightly oblique (~0.07 rad), raw scl_slope 0, AFNI XML header extension (ecode 4, vox_offset > 7 kB). Input for optimal combination / T2* fitting (tedana-like) and per-echo resampling. |
| `sub-02/func/sub-02_task-cuedSGT_run-01_echo-2_bold.nii.gz` | standard | 35.8 MB | Multi-echo BOLD, echo 2 (TE 27 ms) of the run fMRIPrep's CI preprocesses (sub-02 task-cuedSGT run-01): 64x64x33x260, 3.75x3.75x3.8 mm, TR 2 s, LPS storage, slightly oblique (~0.07 rad), raw scl_slope 0, AFNI XML header extension (ecode 4, vox_offset > 7 kB). Input for optimal combination / T2* fitting (tedana-like) and per-echo resampling. |
| `sub-02/func/sub-02_task-cuedSGT_run-01_echo-3_bold.nii.gz` | standard | 33.6 MB | Multi-echo BOLD, echo 3 (TE 43 ms) of the run fMRIPrep's CI preprocesses (sub-02 task-cuedSGT run-01): 64x64x33x260, 3.75x3.75x3.8 mm, TR 2 s, LPS storage, slightly oblique (~0.07 rad), raw scl_slope 0, AFNI XML header extension (ecode 4, vox_offset > 7 kB). Input for optimal combination / T2* fitting (tedana-like) and per-echo resampling. |
| `sub-02/func/sub-02_task-rest_run-01_echo-1_bold.nii.gz` | full | 64.6 MB | Multi-echo resting-state BOLD, echo 1 (TE 13.7 ms): 72x72x46x204, 3 mm isotropic, TR 3 s; a second multi-echo geometry for the full tier. |
| `sub-02/func/sub-02_task-rest_run-01_echo-2_bold.nii.gz` | full | 61.2 MB | Multi-echo resting-state BOLD, echo 2 (TE 30 ms): 72x72x46x204, 3 mm isotropic, TR 3 s; a second multi-echo geometry for the full tier. |
| `sub-02/func/sub-02_task-rest_run-01_echo-3_bold.nii.gz` | full | 58.4 MB | Multi-echo resting-state BOLD, echo 3 (TE 47 ms): 72x72x46x204, 3 mm isotropic, TR 3 s; a second multi-echo geometry for the full tier. |
