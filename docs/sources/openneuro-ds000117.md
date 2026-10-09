# openneuro-ds000117

A typical **single-band 3 T BOLD with complete acquisition metadata**. ds000005, fMRIPrep's main test dataset, has neither SliceTiming nor PhaseEncodingDirection. This run, from the Wakeman & Henson multimodal face-processing dataset, was re-converted with dcm2niix in 2024, so its per-run sidecar has interleaved SliceTiming, PhaseEncodingDirection, TotalReadoutTime and EffectiveEchoSpacing. It is the reference case for slice-timing correction and for metadata-driven SDC.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000117/versions/2.0.0> |
| Version | snapshot `2.0.0`, dataset git commit `74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e`. This snapshot was created on 2026-09-16; the dataset has 13 snapshots, and only this latest one was used. |
| URLs | S3 object versions pinned to the snapshot, with OpenNeuro object endpoints as fallback |
| Integrity | SHA-256 in the catalog; the BOLD was also checked against its git-annex MD5 |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds000117.toml`](../../catalog/openneuro-ds000117.toml) |

## Licence evidence
`dataset_description.json` in snapshot 2.0.0, which is included, says `"License": "CC0"`. Its `HowToAcknowledge` asks users to cite the paper below and to mention the OpenNeuro accession number ds000117.

## Citation
Wakeman DG, Henson RN (2015). A multi-subject, multi-modal human neuroimaging dataset. *Scientific Data* 2:150001. doi:10.1038/sdata.2015.1. Data: OpenNeuro ds000117 (accession number ds000117), version 2.0.0, doi:10.18112/openneuro.ds000117.v2.0.0

## Selection
- **Included.** `sub-01`, `ses-mri`, `task-facerecognition_run-01`: the BOLD in `standard`, with its per-run sidecar and the top-level task sidecar.
- **Not included.**
  - The T1w, the fieldmaps, and the MEG/EEG data.
  - The other runs, because the set already has several 3 T single-band runs.

## Real-world properties worth knowing
- **Geometry.** 64×64×33×208 at 3×3×3.75 mm, TR 2 s, Siemens TrioTim. The run is strongly oblique (~0.46 rad) and stored LAS.
- **Interleaved slice timing.** SliceTiming has 33 distinct, interleaved times.
- **Large sidecar.** The per-run sidecar is 36 KB because it embeds non-standard dcmstack metadata (`dcmmeta_*` keys with per-volume blocks). A sidecar reader must tolerate large unknown keys.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 3 | 39.9 KB |
| standard | 1 | 36.9 MB |
| **total** | **4** | **36.9 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000117/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000117.toml`](../../catalog/openneuro-ds000117.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 931 B | BIDS dataset description; License 'CC0'. |
| `task-facerecognition_bold.json` | smoke | 2.8 KB | Top-level task sidecar (TR 2 s, PhaseEncodingDirection j-, TotalReadoutTime) overridden per run. |
| `sub-01/ses-mri/func/sub-01_ses-mri_task-facerecognition_run-01_bold.nii.gz` | standard | 36.9 MB | Single-band 3 T BOLD with complete acquisition metadata (64x64x33x208 at 3x3x3.75 mm, TR 2 s, Siemens Trio, strongly oblique ~0.46 rad, LAS): slice-timing correction (interleaved SliceTiming) and SDC-ready metadata that ds000005 lacks. |
| `sub-01/ses-mri/func/sub-01_ses-mri_task-facerecognition_run-01_bold.json` | smoke | 36.2 KB | Per-run sidecar re-converted with dcm2niix 2024: SliceTiming (33 interleaved times), PhaseEncodingDirection, TotalReadoutTime, plus ~36 KB of non-standard dcmstack 'dcmmeta_*' keys (a large real-world sidecar). |
