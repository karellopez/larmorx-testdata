# openneuro-ds004884

The data panel's **stroke**: one session of the Aphasia Recovery Cohort, a chronic left-hemisphere stroke (176 mL) with the authors' **manual lesion mask**, its T1w, the T2w the mask was drawn on, a sparse picture-naming run and a rest run. See [`../panel.md`](../panel.md) for the panel.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds004884/versions/1.0.2>: "Aphasia Recovery Cohort (ARC) Dataset" |
| Version | snapshot `1.0.2`, dataset git commit `0885e5939abc8f909a175dd782369b7afc3fdd08` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file was also checked against the snapshot's own content key (the git-annex `MD5E` key of an annexed file, the git blob id of a file kept in git): all match (`tools/panel-survey/fetch_new.py`) |
| Retrieved | 2026-10-24 |
| Licence | **CC0-1.0** |
| DOI | 10.18112/openneuro.ds004884.v1.0.2 |
| Catalog | [`catalog/openneuro-ds004884.toml`](../../catalog/openneuro-ds004884.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.2 (in the collection): `"License": "CC0"`.

## Citation
Gibson M, Newman-Norlund R, Bonilha L, Fridriksson J, Hickok G, Hillis AE, den Ouden DB, Rorden C (2024). The Aphasia Recovery Cohort, an open-source chronic stroke repository. Scientific Data 11:981. doi:10.1038/s41597-024-03819-7 (the dataset's `HowToAcknowledge`). Dataset: OpenNeuro ds004884 v1.0.2, doi:10.18112/openneuro.ds004884.v1.0.2.

## Selection
The dataset spreads each participant over many sessions (the label is the number of days since the stroke), and its lesion masks (`derivatives/lesion_masks/`) are **all drawn on a T2w** and stored on that T2w's grid: each mask's sidecar gives `"SpatialReference": "bids:raw:sub-…_T2w.nii.gz"`. A survey of the snapshot (`tools/panel-survey/arc_lesions.py`, `arc_volumes.py`; listings and the masks only, about 20 KB each) found 228 subjects with a mask and **189 sessions with a mask, a T1w and BOLD together**; none has a field map, and in none does the mask share the T1w's grid (eleven have the same dimensions, 160 × 256 × 256, but their affines differ by 8 to 31 mm).

fMRIPrep 25.2.6 reads a lesion mask only in the T1w's space (`anat/sub-<label>[_ses-<label>]_label-lesion_roi.nii.gz`, subtracted voxel by voxel from a mask on the T1w's grid). So the session was chosen where the T2w and the T1w agree best: for six sessions with large lesions and small BOLD files, a rigid ANTs registration of the T2w to the T1w, started from their headers (`arc_align.sh`, `arc_motion.py`), measured the head motion between the two scans:

| Session | Lesion | Residual rotation | At most, over the brain |
|---|---:|---:|---:|
| **sub-M2079 ses-217** | 176 mL | **0.38°** | **1.1 mm** |
| sub-M2096 ses-640 | 159 mL | 0.40° | 1.3 mm |
| sub-M2094 ses-3078 | 265 mL | 0.86° | 2.3 mm |
| sub-M2087 ses-6127 | 216 mL | 1.20° | 3.5 mm |
| sub-M2074 ses-2183 | 209 mL | 2.69° | 7.5 mm |
| sub-M2099 ses-658 | 248 mL | 3.02° | 7.8 mm |

sub-M2079 (a man of 58 at his stroke, global aphasia, WAB-AQ 25.3 at day 217) is the choice: his T2w and T1w align by their headers to about one voxel. The collection takes the session's T1w, T2w, both BOLD runs, the mask and their sidecars; the diffusion runs are left out.

**For fMRIPrep** the mask must be on the T1w's grid. The catalog keeps the upstream mask
unchanged. The oracle run `ds004884-sub-M2079-noreconall` reads a **derived input**, accepted by the
larmorx orchestrator on 2026-10-24: the mask resampled onto the T1w's grid
(`sub-M2079_ses-217_acq-tfl3p2_run-3_T1w`) by nearest neighbour through both files' scanner
coordinates, without a registration, written by a committed script (larmorx
`validation/investigations/panel-oracle-runs/bids_view.py`, `mask_on_grid`) into the run's BIDS
view as `sub-M2079/ses-217/anat/sub-M2079_ses-217_label-lesion_roi.nii.gz` (176,205 voxels,
176.2 mL, the original's volume; it lies on the infarct in the T1w; SHA-256
`02440da7ebdb5625ce344e4997bd52545a656dc81b544c78c14514574cf962d0`; the script's commit is in the run's `RUN_INFO.txt`). The headers
align the two scans to about one voxel (the table above), which is what makes this resampling
sound without a registration.

## Checked after the fetch
- **Scanner:** every sidecar gives Siemens TrioTim, 3 T (`syngo MR B17`), converted with dcm2niix v1.0.20231010.
- **T1w:** MPRAGE, 192 × 256 × 256 at 1 mm, int16, RAS, TR 2.25 s, TI 0.925 s, GRAPPA 2. **T2w:** T2-SPACE, 160 × 256 × 256 at 1 mm, int16, RAS. **Mask:** 160 × 256 × 256 uint8 on the T2w's grid (qform and sform codes 2), values 0 and 1.
- **Naming BOLD:** 64 × 64 × 33 × 60, 3.25 × 3.25 × 3.2 mm, a **sparse acquisition for overt speech**: `RepetitionTime` 10 s, `DelayTime` 8 s, 33 slices acquired in ascending order within the first 1.95 s; single-band; `PhaseEncodingDirection` j-, `TotalReadoutTime` 0.0321 s.
- **Rest BOLD:** 64 × 64 × 34 × 196, 3.25 × 3.25 × 3.6 mm (3 mm slices, 0.6 mm gap), TR 1.85 s, 34 slices in descending order, GRAPPA 2, `PhaseEncodingDirection` j-, `TotalReadoutTime` 0.0183 s.
- Every image read to its end: complete.

## Defacing
Checked on the fetched files (`tools/panel-survey/deface_check.py`: mid- and para-sagittal slices, and the head's surface from the front and the side at a low threshold):

| File | Result | The site may show |
|---|---|---|
| `…_acq-tfl3p2_run-3_T1w.nii.gz` | defaced: the face cut away below the brow; no nose, mouth or eyes | the head |
| `…_acq-spc3_run-4_T2w.nii.gz` | defaced: the face cut away below the brow; no nose, mouth or eyes | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 10 | 20.5 KB |
| full | 5 | 50.7 MB |
| **total** | **15** | **50.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds004884/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds004884.toml`](../../catalog/openneuro-ds004884.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.5 KB | BIDS dataset description; its License field (CC0) and HowToAcknowledge (Gibson et al., Sci Data 2024) are the licence and citation evidence. |
| `participants.tsv` | smoke | 8.5 KB | Participants table: sub-M2079 is a man of 58 at his stroke, global aphasia (WAB-AQ 25.3) measured 217 days after it; the session label is that day. |
| `participants.json` | smoke | 1.1 KB | Descriptions of the participants table's columns. |
| `task-naming40_bold.json` | smoke | 109 B | Top-level sidecar inherited by the naming task's BOLD (TaskName). |
| `task-rest_bold.json` | smoke | 105 B | Top-level sidecar inherited by the rest BOLD (TaskName). |
| `sub-M2079/ses-217/anat/sub-M2079_ses-217_acq-tfl3p2_run-3_T1w.nii.gz` | full | 4.0 MB | MPRAGE (Siemens TrioTim 3 T, 1 mm, GRAPPA 2, TI 0.925 s) of a left-hemisphere stroke 217 days old, 176 mL lesion (the mask's volume): brain extraction, segmentation and template registration with a large lesion. |
| `sub-M2079/ses-217/anat/sub-M2079_ses-217_acq-tfl3p2_run-3_T1w.json` | smoke | 1.9 KB | BIDS sidecar of the T1w. |
| `sub-M2079/ses-217/anat/sub-M2079_ses-217_acq-spc3_run-4_T2w.nii.gz` | full | 3.9 MB | T2-SPACE (1 mm, sagittal) of the same session: the image the lesion mask was drawn on (the mask sidecar's SpatialReference). |
| `sub-M2079/ses-217/anat/sub-M2079_ses-217_acq-spc3_run-4_T2w.json` | smoke | 1.9 KB | BIDS sidecar of the T2w. |
| `sub-M2079/ses-217/func/sub-M2079_ses-217_task-naming40_acq-epfid2_dir-AP_run-2_bold.nii.gz` | full | 10.7 MB | Picture-naming BOLD with sparse sampling for overt speech: TR 10 s, of which the first 2 s acquire 33 ascending slices (DelayTime 8 s); single-band, PhaseEncodingDirection j-. |
| `sub-M2079/ses-217/func/sub-M2079_ses-217_task-naming40_acq-epfid2_dir-AP_run-2_bold.json` | smoke | 2.6 KB | BIDS sidecar of the naming BOLD. |
| `sub-M2079/ses-217/func/sub-M2079_ses-217_task-rest_acq-epfidp2p2_dir-AP_run-9_bold.nii.gz` | full | 32.1 MB | Resting-state BOLD of the same session: TR 1.85 s, 34 descending slices of 3 mm (gap 0.6 mm), GRAPPA 2, single-band, PhaseEncodingDirection j-. |
| `sub-M2079/ses-217/func/sub-M2079_ses-217_task-rest_acq-epfidp2p2_dir-AP_run-9_bold.json` | smoke | 2.7 KB | BIDS sidecar of the rest BOLD. |
| `derivatives/lesion_masks/sub-M2079/ses-217/anat/sub-M2079_ses-217_acq-spc3_run-4_T2w_desc-lesion_mask.nii.gz` | full | 27.3 KB | The manual lesion mask, drawn by the dataset's authors on the session's T2w and stored on its grid (not the T1w's): the panel's ground-truth lesion. |
| `derivatives/lesion_masks/sub-M2079/ses-217/anat/sub-M2079_ses-217_acq-spc3_run-4_T2w_desc-lesion_mask.json` | smoke | 127 B | Sidecar of the lesion mask. |
