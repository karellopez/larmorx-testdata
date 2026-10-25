# openneuro-ds000005

"Mixed-gambles task", a classic OpenfMRI dataset. It is **fMRIPrep's main test dataset**: fMRIPrep's CircleCI runs on a downsampled copy of it, and its published fMRIPrep outputs are in [`openneuro-derivatives-ds000005-fmriprep`](openneuro-derivatives-ds000005-fmriprep.md). This collection holds subject 01's anatomical images and all three of its BOLD runs at full resolution.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000005/versions/00001> (originally OpenfMRI ds000005) |
| Version | snapshot `00001`, dataset git commit `b094fc2f41487f92d382a1a432165ae58caae386` |
| URLs | Annexed images: `https://s3.amazonaws.com/openneuro.org/ds000005/<path>?versionId=<id>`, an S3 object version pinned to the snapshot. The fallback is OpenNeuro's object endpoint, keyed by the git-annex key. JSON files: OpenNeuro's object endpoint keyed by git blob id, with the snapshot file endpoint as the fallback. All of these come from OpenNeuro's GraphQL API (`snapshot(datasetId:"ds000005", tag:"00001") { files }`). |
| Integrity | SHA-256 in the catalog. Each annexed file was also checked against the MD5 in its git-annex key. |
| Retrieved | 2026-10-09 |
| Licence | **PDDL-1.0** (Open Data Commons Public Domain Dedication and License). This is not CC0: the dataset predates OpenNeuro's CC0 default. |
| Catalog | [`catalog/openneuro-ds000005.toml`](../../catalog/openneuro-ds000005.toml) |

## Licence evidence
The `License` field of `dataset_description.json` in snapshot 00001 reads:

> This dataset is made available under the Public Domain Dedication and License v1.0, whose full text can be found at http://www.opendatacommons.org/licenses/pddl/1.0/. We hope that all users will follow the ODC Attribution/Share-Alike Community Norms (http://www.opendatacommons.org/norms/odc-by-sa/); in particular, while not legally required, we hope that all users of the data will acknowledge the OpenfMRI project and NSF Grant OCI-1131441 (R. Poldrack, PI) in any publications.

## Citation
Tom SM, Fox CR, Trepel C, Poldrack RA (2007). The neural basis of loss aversion in decision-making under risk. *Science* 315(5811):515–518. Please also acknowledge the OpenfMRI project (NSF Grant OCI-1131441), as the licence text asks.

## Selection
- **Subject.** Subject `sub-01`, the subject fMRIPrep's CI and the published derivatives use.
- **Images.** The T1w, the in-plane T2 and the three `task-mixedgamblestask` BOLD runs.
- **Metadata.** The dataset has no per-image sidecars. All BOLD metadata comes from the single top-level `task-mixedgamblestask_bold.json`, which holds only `RepetitionTime` and `TaskName` (no SliceTiming and no PhaseEncodingDirection). That makes it a realistic "minimal metadata" case.
- **Not included.** `events.tsv` and `participants.tsv` are not needed for preprocessing.
- **Tiers.**
  - Run 3 is the **typical single-band BOLD benchmark**: 64×64×34×240 int16. It goes in `full` with the `benchmark` tag.
  - Runs 1 and 2 are in `standard`.
  - The T1w is the smoke tier's real anatomical.

## Real-world properties worth knowing
- **T1w geometry.** The T1w has anisotropic voxels (1 × 1.33 × 1.33 mm) and is stored RAS. Other subjects in the dataset have scaled int16 data. In sub-01 the raw scl_slope is 1.
- **BOLD storage.** The BOLD runs are LAS (qfac −1) with qform = sform = 1. Their headers are not oblique, yet the published BOLD→T1w registration contains a ~37° rotation.
- **Run 1 is pre-masked.** 71% of run 1's voxels are exactly zero in every volume, against 2% in runs 2 and 3. Run 1 compresses to 16.5 MB instead of ~39 MB. It is a real case of a BOLD whose background is already masked out.
- **In-plane T2 scaling.** The in-plane T2 has scl_slope = 0, which the NIfTI standard defines as "no scaling".


## The data panel
Every file of this collection is in the [data panel](../panel.md) (tag `panel`, 2026-10-24), and this subject has an fMRIPrep 25.2.6 oracle run (`ds000005-sub-01-noreconall`). After the panel's fetch every file was checked again against the snapshot's own content key (git-annex key or git blob id) and every image read to its end (complete); every anatomical image was checked for defacing (`tools/panel-survey/deface_check.py`: mid- and para-sagittal slices, the head's surface from the front and the side at a low threshold).

| File | Defacing | The site may show |
|---|---|---|
| `sub-01/anat/sub-01_T1w.nii.gz` | defaced: the face's voxels set to 0 (OpenfMRI's defacing); no nose, mouth or eyes in the slices or on the surface | the head |
| `sub-01/anat/sub-01_inplaneT2.nii.gz` | 34 axial slices of 4 mm that end above the eyes: no face in the field of view | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 3 | 5.5 MB |
| standard | 3 | 56.0 MB |
| full | 1 | 38.9 MB |
| **total** | **7** | **100.4 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000005/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000005.toml`](../../catalog/openneuro-ds000005.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 796 B | BIDS dataset description; its License field (PDDL-1.0) is the licence evidence for this collection. |
| `task-mixedgamblestask_bold.json` | smoke | 67 B | Top-level task sidecar (RepetitionTime, TaskName) inherited by every BOLD run: exercises the BIDS inheritance principle; the only BOLD metadata in this dataset (no SliceTiming, no PhaseEncodingDirection). |
| `sub-01/anat/sub-01_T1w.nii.gz` | smoke | 5.5 MB | The reference real T1w for smoke tests and fMRIPrep's main CI subject: 160x192x192 int16, 1x1.33x1.33 mm (anisotropic), RAS, qform=sform=1, OpenfMRI-era conversion. No sidecar JSON exists in the dataset. |
| `sub-01/anat/sub-01_inplaneT2.nii.gz` | standard | 691.1 KB | In-plane T2 matching the BOLD slice prescription (128x128x34, 1.56x1.56x4 mm, LAS); raw scl_slope = 0 (meaning 'no scaling' per the NIfTI spec), an edge case for readers that apply scl_slope blindly. |
| `sub-01/func/sub-01_task-mixedgamblestask_run-01_bold.nii.gz` | standard | 16.5 MB | BOLD run 1 of fMRIPrep's main CI subject: 64x64x34x240, 3.125x3.125x4 mm, TR 2 s, int16, LAS (qfac -1), single-band. Upstream quirk: 71% of its voxels are exactly zero in every volume (background already masked out), versus 2% in runs 2-3, so it compresses to 16.5 MB instead of ~39 MB; a real case of a pre-masked BOLD for brain-mask and boldref estimation. |
| `sub-01/func/sub-01_task-mixedgamblestask_run-02_bold.nii.gz` | standard | 38.8 MB | BOLD run 2 of sub-01 (64x64x34x240, TR 2 s, LAS); with run 1 gives a multi-run session for run-level workflows (per-run boldref, registration to the T1w). |
| `sub-01/func/sub-01_task-mixedgamblestask_run-03_bold.nii.gz` | full | 38.9 MB | BOLD run 3 of sub-01; the 'typical single-band BOLD' benchmark input: 64x64x34x240 int16 (67 MB uncompressed), the classic 3T OpenfMRI acquisition used for head-motion correction, slice-timing and resampling benchmarks. |
