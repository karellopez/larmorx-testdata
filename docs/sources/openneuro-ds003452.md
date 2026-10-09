# openneuro-ds003452

The **long multiband BOLD benchmark**. DMCC13benchmark is a subset of the Dual Mechanisms of Cognitive Control project, released specifically to benchmark preprocessing pipelines; its authors compared fMRIPrep with the HCP Pipelines on it. One 650-volume multiband-4 task run with its sbref and the session's 0.8 mm T1w are included, all in the `full` tier.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds003452/versions/1.0.1> |
| Version | snapshot `1.0.1`, dataset git commit `8484f21551af53fcf2bc53878f18ce93dc2d29da` |
| URLs | S3 object versions pinned to the snapshot, with OpenNeuro object endpoints as fallback |
| Integrity | SHA-256 in the catalog; annexed files also checked against their git-annex MD5 |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds003452.toml`](../../catalog/openneuro-ds003452.toml) |

## Licence evidence
`dataset_description.json` in snapshot 1.0.1, which is included, says `"License": "CC0"`.

## Citation
Etzel JA, Jeffers M, Braver TS. *DMCC13benchmark*. OpenNeuro ds003452, version 1.0.1. doi:10.18112/openneuro.ds003452.v1.0.1. See the dataset README for the related fMRIPrep and HCP-pipeline comparisons.

## Selection
- **Benchmark run.** Subject `sub-f1031ax`, session `wave1bas`, `task-Cuedts_acq-mb4AP_run-1`:
  - 90×90×60 voxels × **650 volumes** at 2.4 mm, TR 1.2 s
  - multiband 4
  - 467 MB compressed, 632 MB uncompressed
- **sbref.** The run's sbref is included.
- **T1w.** The session's **0.8 mm** T1w, also a second high-resolution anatomical benchmark input.
- **Metadata.** All sidecars are in `smoke`.
- **Alternatives not included:**
  - ds003540 (Emory "Which multiband factor", multiband 12, 688 volumes, 799 MB)
  - ds000221 (MPI-Leipzig LEMON rest, 657 volumes, no sbref)

## Real-world properties worth knowing
- **Data types.** The BOLD is int16, but its sbref is uint16.
- **Strongly oblique.** The run is strongly oblique (~0.44 rad), LAS.
- **Slice timing.** SliceTiming has 15 unique times for 60 slices.
- **T1w.** The T1w is scaled int16 (scl_slope 0.0625, scl_inter 2047.5) and slightly oblique (~0.1 rad).


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 4 | 8.8 KB |
| full | 3 | 490.9 MB |
| **total** | **7** | **490.9 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds003452/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds003452.toml`](../../catalog/openneuro-ds003452.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 990 B | BIDS dataset description; License 'CC0'. |
| `sub-f1031ax/ses-wave1bas/func/sub-f1031ax_ses-wave1bas_task-Cuedts_acq-mb4AP_run-1_bold.nii.gz` | full | 467.5 MB | Long multiband BOLD benchmark: 90x90x60x650 at 2.4 mm, TR 1.2 s, multiband 4 (CMRR), oblique ~0.44 rad, int16; 467 MB compressed / 632 MB uncompressed. The DMCC13benchmark was built to compare fMRIPrep with the HCP pipelines. |
| `sub-f1031ax/ses-wave1bas/func/sub-f1031ax_ses-wave1bas_task-Cuedts_acq-mb4AP_run-1_bold.json` | smoke | 3.0 KB | Per-run sidecar (MultibandAccelerationFactor 4, 15 unique slice times, PhaseEncodingDirection j-, TotalReadoutTime). |
| `sub-f1031ax/ses-wave1bas/func/sub-f1031ax_ses-wave1bas_task-Cuedts_acq-mb4AP_run-1_sbref.nii.gz` | full | 764.2 KB | Single-band reference of the benchmark run (90x90x60 uint16). |
| `sub-f1031ax/ses-wave1bas/func/sub-f1031ax_ses-wave1bas_task-Cuedts_acq-mb4AP_run-1_sbref.json` | smoke | 3.0 KB | Sidecar of the sbref. |
| `sub-f1031ax/ses-wave1bas/anat/sub-f1031ax_ses-wave1bas_T1w.nii.gz` | full | 22.7 MB | 0.8 mm isotropic T1w of the same session (208x300x320, int16 scaled, slightly oblique ~0.1 rad): the anatomical needed to run the benchmark end to end, and a second high-resolution (3 T) anatomical benchmark input. |
| `sub-f1031ax/ses-wave1bas/anat/sub-f1031ax_ses-wave1bas_T1w.json` | smoke | 1.7 KB | Sidecar of the T1w. |
