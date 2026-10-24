# openneuro-ds005752

The **direct-fieldmap** case. This is a GE DISCOVERY MR750 (3 T) session from the NIMH Healthy Research Volunteer Dataset. It includes the scanner's own B0 map in Hz (BIDS `_fieldmap` + `_magnitude`) and the resting-state BOLD that map was acquired for. ds001600 has every Siemens fieldmap flavour except a direct fieldmap, so this collection completes the set. It also brings a second vendor: a GE EPI and a GE IR-FSPGR T1w.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds005752/versions/2.1.0> |
| Version | snapshot `2.1.0`, dataset git commit `f6c800b5f9fb5990683c86d278cb3e944c93f8b0` |
| URLs | S3 object versions pinned to the snapshot (this dataset is exported with versionIds for text files too), with OpenNeuro object and snapshot endpoints as fallback |
| Integrity | SHA-256 in the catalog; matches the `SHA256E` git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds005752.toml`](../../catalog/openneuro-ds005752.toml) |

## Licence evidence
Three statements in the snapshot agree that the dataset is CC0:
- **Description field.** `dataset_description.json` (included) says `"License": "CC0"`.
- **Licence file.** The top-level `LICENSE` (included) is the CC0 1.0 Universal legal code.
- **README.** It says the dataset is licensed under CC0 v1.0.

## Citation
Nugent AC, Thomas AG, Mahoney M, Gibbons A, Smith JT, Charles AJ, Shaw JS, Stout JD, Namyst AM, Basavaraj A, Earl E, Riddle T, Snow J, Japee S, Pavletic AJ, Sinclair S, Roopchansingh V, Bandettini PA, Chung J (2022). The NIMH intramural healthy volunteer dataset: A comprehensive MEG, MRI, and behavioral resource. *Scientific Data* 9:518. doi:10.1038/s41597-022-01623-9. Dataset doi:10.18112/openneuro.ds005752.v2.1.0

## Why this dataset
The research step scanned the `fmap/` folders of subjects 1–5 in all 1,188 public OpenNeuro MRI datasets. About 25 datasets had a `*_fieldmap.nii.gz`. The others were rejected for the following reasons:

| Datasets | Reason for rejection |
|---|---|
| ds000217, ds004553 | Fieldmap computed with FSL |
| ds004158, ds004597, ds004743, ds008507, ds006833, ds004786 | Fieldmap derived from TOPUP |
| ds001946 | Mislabelled: a raw Siemens phase image |
| ds004636, ds002738, ds002316 | BOLD runs of 0.7–3.3 GB, fieldmaps stored as 4D/5D |
| ds007921 | S3 objects return 403 |
| ds001771 | Licence CC BY-NC-SA |

ds005752 was the only candidate that met all of these:
- a scanner-generated map with no FSL involvement;
- a CC0 licence;
- a moderate BOLD size;
- files that download.

## How the fieldmap was produced
- **Scanner and sequence.** GE's product B0-mapping sequence (PSD "B0rf": 2D gradient echo, 64×64, 3.4 mm slices, TR 600 ms) on a DISCOVERY MR750 running software DV26.
- **Reconstruction.** The scanner reconstructed the map as a field map in Hz. The DICOM ImageType is `…/FIELDMAPHZ`, and the series is "B0 Map - rsfMRI - RKV".
- **Conversion.** dcm2niix v1.0.20211006, run through Dcm2bids.
- **Values.** int16, with scl_slope 1, holding Hz directly (−217 to +217). The background outside the head is not masked.

## Selection
- **Fieldmap.** The fieldmap and magnitude, with sidecars, in `smoke`. They are about 0.45 MB, so a direct-fieldmap case fits the smoke tier.
- **BOLD.** The `dir-forward` resting-state BOLD, in `standard`. It is 64×64×48×200 at TR 3 s and shares the fieldmap's grid exactly.
- **Reversed-blip run.** The 10-volume `dir-reverse` run, in `standard`.
- **T1w.** The IR-FSPGR T1w, in `standard`.
- **Metadata.** `dataset_description.json` and `LICENSE`.
- **Not included.** The DWI fieldmap (`acq-dwi`) and the other modalities.

## Real-world gaps worth knowing
- **No link from fieldmap to BOLD.** Nothing links the fieldmap to the BOLD: there is no `IntendedFor`, `B0FieldIdentifier` or `B0FieldSource`. The association is implicit: the `acq-bold` label, the series description and the shared session. This is a real case for "fieldmap present but unassigned" logic. A test that needs an explicit link must inject `IntendedFor: ["bids::sub-ON01016/ses-01/func/sub-ON01016_ses-01_task-rest_dir-forward_bold.nii.gz"]` itself.
- **Reversed-blip run with identical metadata.** The `dir-reverse` run's sidecar declares the same `PhaseEncodingDirection` (`j`) and `PhaseEncodingPolarityGE` (`Flipped`) as the forward run. dcm2niix did not record the GE blip reversal, so the polarity cannot be derived from metadata alone.
- **T1w header.** The T1w has `xyzt_units` = 2 (millimetres only) and carries an AFNI header extension (ecode 4).


## The data panel
Every file of this collection is in the [data panel](../panel.md) (tag `panel`, 2026-10-24), and this subject has an fMRIPrep 25.2.6 oracle run (`ds005752-sub-ON01016-noreconall`). After the panel's fetch every file was checked again against the snapshot's own content key (git-annex key or git blob id) and every image read to its end (complete); every anatomical image was checked for defacing (`tools/panel-survey/deface_check.py`: mid- and para-sagittal slices, the head's surface from the front and the side at a low threshold).

| File | Defacing | The site may show |
|---|---|---|
| `sub-ON01016/ses-01/anat/sub-ON01016_ses-01_acq-FSPGR_rec-SCIC_T1w.nii.gz` | defaced: the face cut away below the brow (the chin remains below the cut); no nose, mouth or eyes | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 9 | 472.2 KB |
| standard | 3 | 59.6 MB |
| **total** | **12** | **60.0 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds005752/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds005752.toml`](../../catalog/openneuro-ds005752.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 2.4 KB | BIDS dataset description; License 'CC0'. |
| `LICENSE` | smoke | 7.0 KB | CC0 1.0 Universal legal code shipped with the dataset (licence evidence). |
| `sub-ON01016/ses-01/fmap/sub-ON01016_ses-01_acq-bold_fieldmap.nii.gz` | smoke | 249.0 KB | Direct B0 fieldmap in Hz reconstructed by the GE scanner (product 'B0rf' sequence, ImageType FIELDMAPHZ, converted by dcm2niix; no FSL involvement): 64x64x48 int16, values -217..217 Hz with an unmasked noisy background, on exactly the BOLD grid. The 'fieldmap' (direct) SDC case missing from ds001600. |
| `sub-ON01016/ses-01/fmap/sub-ON01016_ses-01_acq-bold_fieldmap.json` | smoke | 1.7 KB | Fieldmap sidecar: Units 'Hz', EchoTime; real-world gap: no IntendedFor, B0FieldIdentifier or B0FieldSource, so the link to the rest run is implicit (acq-bold label, same session). |
| `sub-ON01016/ses-01/fmap/sub-ON01016_ses-01_acq-bold_magnitude.nii.gz` | smoke | 203.7 KB | Magnitude image of the GE B0 map (same grid), used to register the fieldmap and build its mask. |
| `sub-ON01016/ses-01/fmap/sub-ON01016_ses-01_acq-bold_magnitude.json` | smoke | 1.6 KB | Sidecar of the fieldmap magnitude. |
| `sub-ON01016/ses-01/func/sub-ON01016_ses-01_task-rest_dir-forward_bold.nii.gz` | standard | 50.5 MB | GE resting-state BOLD (64x64x48x200, 3.44x3.44x3.4 mm, TR 3 s, LAS) on the fieldmap grid: the run the B0 map is for; a GE (non-Siemens) EPI. |
| `sub-ON01016/ses-01/func/sub-ON01016_ses-01_task-rest_dir-forward_bold.json` | smoke | 2.5 KB | BOLD sidecar: PhaseEncodingDirection j, TotalReadoutTime, EffectiveEchoSpacing, SliceTiming and the GE-specific PhaseEncodingPolarityGE 'Flipped'. |
| `sub-ON01016/ses-01/func/sub-ON01016_ses-01_task-rest_dir-reverse_bold.nii.gz` | standard | 2.5 MB | 10-volume reversed-blip EPI acquired as a BOLD run. Upstream metadata quirk: its sidecar declares the same PhaseEncodingDirection/PhaseEncodingPolarityGE as the forward run (dcm2niix did not record the GE blip reversal), so metadata alone cannot tell the two polarities apart. |
| `sub-ON01016/ses-01/func/sub-ON01016_ses-01_task-rest_dir-reverse_bold.json` | smoke | 2.5 KB | Sidecar of the reversed-blip run (identical phase-encoding fields to the forward run). |
| `sub-ON01016/ses-01/anat/sub-ON01016_ses-01_acq-FSPGR_rec-SCIC_T1w.nii.gz` | standard | 6.5 MB | GE IR-FSPGR T1w with SCIC intensity correction (196x256x256 at 1.2x1.05x1.05 mm, RAS, xyzt_units mm only, AFNI header extension ecode 4): a GE anatomical contrast, different from the Siemens MPRAGEs elsewhere in the set. |
| `sub-ON01016/ses-01/anat/sub-ON01016_ses-01_acq-FSPGR_rec-SCIC_T1w.json` | smoke | 1.6 KB | Sidecar of the T1w (GE DISCOVERY MR750, InversionTime). |
