# openneuro-ds005454

The **7 T acquisition** of the set: the training dataset of the fMRIPrep boot camp (CMU/Geneva, 2024), acquired on a Siemens MAGNETOM Terra.X. It is clean, modern BIDS, converted with heudiconv and dcm2niix 2024; every sidecar records `MagneticFieldStrength: 7`. Its fieldmap is linked to the BOLD through `B0FieldIdentifier`/`B0FieldSource` instead of `IntendedFor`. Subject 16 is the one used here.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds005454/versions/1.0.0> |
| Version | snapshot `1.0.0`, dataset git commit `cdd3369413f11e817fe5c72bfe73b0b9e035d839` |
| URLs | S3 object versions pinned to the snapshot, with OpenNeuro object endpoints as fallback (as for [ds000005](openneuro-ds000005.md)) |
| Integrity | SHA-256 in the catalog. This dataset uses `SHA256E` git-annex keys, and the hash in each key matches the catalog hash. |
| Retrieved | 2026-10-09 |
| Licence | **CC-BY-4.0** (the stricter of two conflicting statements, see below) |
| Catalog | [`catalog/openneuro-ds005454.toml`](../../catalog/openneuro-ds005454.toml) |

## Licence evidence and conflict
The snapshot makes two licence statements that disagree:

- **`dataset_description.json`:** `"License": "CC0"` and `"HowToAcknowledge": "Cite OpenNeuro's DOI"`.
- **The top-level `LICENSE` file:** the full legal code of **Creative Commons Attribution 4.0 International**.

Both allow redistribution and use in tests. The catalog records the more demanding one, CC-BY-4.0, which only adds the obligation to attribute, and cites the dataset DOI as the authors ask. Both files are in the collection as evidence.

## Citation
Sleight EC, Esteban O, Grouiller F. *fMRIPrep boot camp — 7T training dataset*. OpenNeuro ds005454, version 1.0.0. doi:10.18112/openneuro.ds005454.v1.0.0

## Selection
- **Anatomical images.** Two MP2RAGE UNI images on the same 224×272×288 grid at 0.8 mm:
  - `acq-denoised`: the vendor-denoised image, used as the T1w, in `standard`.
  - `acq-mp2rage`: the raw UNI, in `full`. It doubles as the **high-resolution anatomical benchmark** (0.8 mm isotropic).
- **Fieldmap.** The GRE phase-difference fieldmap: two magnitudes and a phasediff, in `standard`.
- **BOLD.** The resting-state BOLD, in `full`. It doubles as a **7 T high-resolution BOLD benchmark**: 160×160×96×280 at 1.4 mm, 607 MB compressed.
- **Metadata.** All sidecars, the top-level `task-rest_bold.json`, `dataset_description.json` and `LICENSE` are in `smoke`.
- **Not included.**
  - The `task-mixed` run (646 MB), the T2w and `events.tsv` add no new properties.
  - This dataset has no sbref; sbref comes from [ds006010](openneuro-ds006010.md) and [ds003452](openneuro-ds003452.md).

## Real-world properties worth knowing
- **MP2RAGE scaling.** The MP2RAGE images are scaled int16, with scl_slope 0.0625 and scl_inter 2047.5.
- **MP2RAGE background noise.** The raw UNI shows MP2RAGE's salt-and-pepper background noise, a known failure mode for brain extraction and N4 bias correction.
- **Phasediff scaling.** The phasediff is scaled too (scl_slope 2, scl_inter −4096).
- **BOLD and fieldmap geometry.** Both are oblique (~0.39 rad) and LAS. The fieldmap grid (112×112×70 at 2 mm) differs from the BOLD grid.
- **BOLD acceleration.** The BOLD uses multiband 4 plus in-plane GRAPPA 3. Its SliceTiming has 24 unique times for 96 slices.


## The data panel
Every file of this collection is in the [data panel](../panel.md) (tag `panel`, 2026-10-24), and this subject has an fMRIPrep 25.2.6 oracle run (`ds005454-sub-16-noreconall`). After the panel's fetch every file was checked again against the snapshot's own content key (git-annex key or git blob id) and every image read to its end (complete); every anatomical image was checked for defacing (`tools/panel-survey/deface_check.py`: mid- and para-sagittal slices, the head's surface from the front and the side at a low threshold). Its licence (the stricter reading, CC BY 4.0) asks for attribution: the documentation site's evidence prints this dataset's credit line wherever its data appear (2026-10-24).

| File | Defacing | The site may show |
|---|---|---|
| `sub-16/anat/sub-16_acq-denoised_T1w.nii.gz` | defaced: the face cut away below the brow; no nose, mouth or eyes | the head |
| `sub-16/anat/sub-16_acq-mp2rage_T1w.nii.gz` | defaced: the same zeroed block as the denoised image (same grid); sagittal slices across the face's width show no nose or lips (the noisy MP2RAGE background defeats a surface rendering) | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 9 | 39.0 KB |
| standard | 4 | 23.0 MB |
| full | 2 | 631.7 MB |
| **total** | **15** | **654.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds005454/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds005454.toml`](../../catalog/openneuro-ds005454.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 496 B | BIDS dataset description (License 'CC0', DatasetDOI); see the docs for the conflicting LICENSE file. |
| `LICENSE` | smoke | 18.7 KB | Top-level LICENSE file shipped in the snapshot: the CC BY 4.0 legal code, which conflicts with License 'CC0' in dataset_description.json; kept as licence evidence (the catalog applies the stricter CC-BY-4.0). |
| `task-rest_bold.json` | smoke | 2.3 KB | Top-level resting-state sidecar (7 T Siemens MAGNETOM Terra.X, MultibandAccelerationFactor 4, GRAPPA 3, TR 1.5 s, TotalReadoutTime). |
| `sub-16/anat/sub-16_acq-denoised_T1w.nii.gz` | standard | 19.9 MB | 7 T MP2RAGE UNI image after vendor denoising (224x272x288 at 0.8x0.8x0.8 mm, int16 scaled with scl_slope 0.0625/scl_inter 2047.5, slightly oblique ~0.05 rad): the 7 T anatomical of the set; high resolution and 7 T B1 inhomogeneity stress N4, brain extraction and registration. |
| `sub-16/anat/sub-16_acq-denoised_T1w.json` | smoke | 2.2 KB | Sidecar of the denoised MP2RAGE T1w (MagneticFieldStrength 7). |
| `sub-16/anat/sub-16_acq-mp2rage_T1w.nii.gz` | full | 24.6 MB | High-resolution anatomical benchmark input: the raw 7 T MP2RAGE UNI (0.8 mm isotropic, 17.5 M voxels) with its characteristic salt-and-pepper background noise, same grid as the denoised T1w. |
| `sub-16/anat/sub-16_acq-mp2rage_T1w.json` | smoke | 2.2 KB | Sidecar of the raw MP2RAGE UNI. |
| `sub-16/fmap/sub-16_magnitude1.nii.gz` | standard | 846.9 KB | 7 T GRE fieldmap, first-echo magnitude (112x112x70 at 2x2x2.1 mm, TE 3.06 ms, oblique like the BOLD). |
| `sub-16/fmap/sub-16_magnitude1.json` | smoke | 3.1 KB | Sidecar of magnitude1 (B0FieldIdentifier 'gre16'). |
| `sub-16/fmap/sub-16_magnitude2.nii.gz` | standard | 843.6 KB | 7 T GRE fieldmap, second-echo magnitude (TE 4.08 ms). |
| `sub-16/fmap/sub-16_magnitude2.json` | smoke | 3.1 KB | Sidecar of magnitude2. |
| `sub-16/fmap/sub-16_phasediff.nii.gz` | standard | 1.4 MB | 7 T phase-difference map stored as scaled int16 (scl_slope 2, scl_inter -4096, i.e. -4096..4094 after scaling): phasediff whose physical range only appears after applying scl_slope/inter. |
| `sub-16/fmap/sub-16_phasediff.json` | smoke | 3.2 KB | Sidecar of the phasediff: EchoTime1/EchoTime2 and B0FieldIdentifier 'gre16' (linked to the BOLD by B0FieldSource rather than IntendedFor). |
| `sub-16/func/sub-16_task-rest_bold.nii.gz` | full | 607.2 MB | 7 T resting-state BOLD (160x160x96x280 at 1.4 mm isotropic, TR 1.5 s, multiband 4 + GRAPPA 3, oblique ~0.39 rad, 1.38 GB uncompressed): high-resolution BOLD benchmark for HMC/SDC/resampling. |
| `sub-16/func/sub-16_task-rest_bold.json` | smoke | 3.7 KB | Per-run BOLD sidecar: SliceTiming (96 slices, 24 unique times), PhaseEncodingDirection j-, TotalReadoutTime, B0FieldSource 'gre16'. |
