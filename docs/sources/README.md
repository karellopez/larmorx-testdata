# Data sources

This directory documents where every downloaded (non-synthetic) file in the catalog comes from. There is one page per collection, giving:

- **Origin**, with the exact snapshot, tag or commit.
- **Licence and evidence:** the licence, with a quote from `dataset_description.json`, `template_description.json`, `LICENSE` or `COPYING`.
- **Citation.**
- **File rationale:** for each file, *why it is in the set*.

Synthetic files under `data/synthetic/` are documented by their generator in `generators/` and by a page here: [synthetic-nifti.md](synthetic-nifti.md), [synthetic-resampling.md](synthetic-resampling.md), [synthetic-tshift.md](synthetic-tshift.md), [synthetic-series-resampling.md](synthetic-series-resampling.md), [synthetic-hmc.md](synthetic-hmc.md), [synthetic-ants-filters.md](synthetic-ants-filters.md).

**Conventions shared by all collections**
- **Pinned URLs.** Every URL is pinned to a version:
  - OpenNeuro: S3 object versions of a snapshot (`?versionId=`), or OpenNeuro's content-addressed object endpoint.
  - GitHub: raw files at a commit.
  - ITK: IPFS CIDs.
  - S3 buckets with versioning: TemplateFlow and OpenNeuroDerivatives.

  Most files also have a second fallback URL.
- **Verified content.** Every file was downloaded and hashed (SHA-256, size). It was then cross-checked against the upstream content key where one exists:
  - the git-annex MD5E/SHA256E key for OpenNeuro, OpenNeuroDerivatives and TemplateFlow;
  - the CID digest for ITK.

  Finally, the whole catalog was re-downloaded into an empty cache with `python -m larmorx_testdata fetch --tier full --jobs 6`, which verifies every hash. Every fallback URL was content-checked as well.
- **Retrieval date.** All files were retrieved on 2026-10-09, except the [data panel](../panel.md)'s additions, retrieved on 2026-10-24 (each of those files was also checked against its snapshot's own content key: the git-annex key of an annexed file, the git blob id of a file kept in git).
- **Sizes.** Sizes are in decimal units (1 MB = 10^6 bytes). The `list` command prints binary units (MiB) labelled "MB".

## Budgets
Each tier includes the smaller ones. The totals below are for the real-data collections listed here; the synthetic collection is maintained separately and not counted here.

| Tier | Files | Size | Budget |
|---|---:|---:|---:|
| smoke | 364 | 20.1 MB | ≤ 50 MB |
| standard (incl. smoke) | 518 | 1.23 GB | ≤ 2 GB |
| full (everything) | 584 | 4.05 GB | unbounded |

The [data panel](../panel.md)'s 219 files (2.35 GB, tag `panel`) are in these totals; its images are in `full`.

## Collections
Cells give *files / size* per tier (not cumulative). Licence names are SPDX identifiers, except for two:
- **`MNI-ICBM152`** is the McConnell Brain Imaging Centre permissive notice; see [templateflow-MNI152NLin2009cAsym](templateflow-MNI152NLin2009cAsym.md).
- **`CC-BY-SA`** is Creative Commons Attribution-ShareAlike with no version given; see [openneuro-ds001600](openneuro-ds001600.md).

### Format and I/O reference files

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [nibabel-testdata](nibabel-testdata.md) | MIT | 13 / 819.1 KB | – | – | 13 / 819.1 KB | NIfTI-1/2, Analyze header, MGZ test files of nibabel 5.3.2 |
| [itk-testdata](itk-testdata.md) | Apache-2.0 | 27 / 437.5 KB | – | – | 27 / 437.5 KB | Analyze .hdr/.img pairs (LE/BE, .img.gz), q/sform variants, units, 2D registration pair |

### DICOM: files as the scanners write them

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [dcm-qa-bsd2](dcm-qa-bsd2.md) | BSD-2-Clause | 68 / 2.6 MB | 45 / 18.2 MB | – | 113 / 20.8 MB | single images of every maker from dcm2niix's public validation sets (tag `dicom`) |
| [dcm-qa-cc0](dcm-qa-cc0.md) | CC0-1.0 | 1 / 2.2 KB | 8 / 9.4 MB | – | 9 / 9.4 MB | the same, from the sets in the public domain |

### fMRIPrep core: test dataset, published outputs, templates

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [openneuro-ds000005](openneuro-ds000005.md) | PDDL-1.0 | 3 / 5.5 MB | 3 / 56.0 MB | 1 / 38.9 MB | 7 / 100.4 MB | fMRIPrep's main test subject: T1w, in-plane T2, 3 single-band BOLD runs |
| [openneuro-derivatives-ds000005-fmriprep](openneuro-derivatives-ds000005-fmriprep.md) | PDDL-1.0 | 27 / 2.0 MB | 23 / 270.4 MB | – | 50 / 272.4 MB | fMRIPrep 21.0.1 + FreeSurfer 6.0.1 outputs of sub-01 (masks, dseg, .h5/.txt/.lta transforms, MGZ/MGH) |
| [openneuro-ds000210](openneuro-ds000210.md) | PDDL-1.0 | 8 / 3.6 KB | 4 / 120.5 MB | 3 / 184.3 MB | 15 / 304.7 MB | multi-echo BOLD (3 echoes) of fMRIPrep's CI subject; float64 PIR T1w |
| [templateflow-MNI152NLin2009cAsym](templateflow-MNI152NLin2009cAsym.md) | MNI-ICBM152 | 5 / 2.0 MB | 6 / 22.3 MB | – | 11 / 24.2 MB | fMRIPrep's default output space at 1 and 2 mm, masks, probsegs, boldref |
| [templateflow-OASIS30ANTs](templateflow-OASIS30ANTs.md) | CC-BY-4.0 | 2 / 183.0 KB | 3 / 35.2 MB | – | 5 / 35.4 MB | fMRIPrep's brain-extraction template and priors |
| [templateflow-MNI152Lin](templateflow-MNI152Lin.md) | MNI-ICBM152 | 2 / 2.6 KB | 2 / 1.5 MB | – | 4 / 1.5 MB | 91x109x91 2 mm MNI grid (substitute for FSL's MNI152NLin6Asym) |

### Fieldmaps / susceptibility distortion correction

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [openneuro-ds001600](openneuro-ds001600.md) | CC-BY-SA | 27 / 1.4 MB | 14 / 14.8 MB | – | 41 / 16.2 MB | Siemens phasediff, two-phase and (mismatched) PEPOLAR fieldmaps + targets |
| [openneuro-ds005752](openneuro-ds005752.md) | CC0-1.0 | 9 / 472.2 KB | 3 / 59.6 MB | – | 12 / 60.0 MB | GE scanner B0 map in Hz (direct fieldmap), GE BOLD and IR-FSPGR T1w |
| [openneuro-ds006736](openneuro-ds006736.md) | CC0-1.0 | 7 / 569.0 KB | 2 / 36.2 MB | – | 9 / 36.8 MB | clean PEPOLAR-only SE-EPI pair with IntendedFor + BOLD + T1w |
| [openneuro-ds005040](openneuro-ds005040.md) | CC0-1.0 | 6 / 8.8 KB | 4 / 24.0 MB | – | 10 / 24.0 MB | Philips PEPOLAR GE-EPI pair (dir-A/P), scaled Philips data |

### Acquisition variety and benchmarks

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [openneuro-ds006010](openneuro-ds006010.md) | CC0-1.0 | 5 / 1.1 MB | 2 / 121.3 MB | – | 7 / 122.4 MB | CMRR multiband-3 BOLD with sbref (uint16) |
| [openneuro-ds005454](openneuro-ds005454.md) | CC-BY-4.0 | 9 / 39.0 KB | 4 / 23.0 MB | 2 / 631.7 MB | 15 / 654.8 MB | 7 T: 0.8 mm MP2RAGE, B0FieldIdentifier-linked phasediff, 1.4 mm MB BOLD |
| [openneuro-ds000117](openneuro-ds000117.md) | CC0-1.0 | 3 / 39.9 KB | 1 / 36.9 MB | – | 4 / 36.9 MB | single-band BOLD with complete per-run metadata (interleaved SliceTiming) |
| [openneuro-ds003452](openneuro-ds003452.md) | CC0-1.0 | 4 / 8.8 KB | – | 3 / 490.9 MB | 7 / 490.9 MB | 650-volume multiband-4 BOLD benchmark + sbref + 0.8 mm T1w |

### Acquisition variety: the data panel's multiband sets

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [openneuro-ds004958](openneuro-ds004958.md) | CC0-1.0 | 13 / 136.5 KB | – | 11 / 727.3 MB | 24 / 727.4 MB | multiband-8 BOLD (600 volumes, TR 0.8 s) with sbref, SE pair and GRE phase difference, 3 T MP2RAGE, multi-echo MPRAGE, T2-SPACE |
| [openneuro-ds002603](openneuro-ds002603.md) | CC0-1.0 | 8 / 10.7 KB | – | 8 / 246.8 MB | 16 / 246.8 MB | Philips single-band and multiband-4 BOLD (588 volumes, TR 0.55 s), per-run reversed-PE EPIs, phase difference |

### Populations

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [openneuro-ds000228](openneuro-ds000228.md) | CC0-1.0 | 5 / 501.7 KB | 1 / 5.4 MB | 1 / 28.8 MB | 7 / 34.7 MB | pediatric T1w and BOLD (3.5 years), descending slices |
| [openneuro-ds003592](openneuro-ds003592.md) | CC0-1.0 | 7 / 11.1 KB | 1 / 9.4 MB | 4 / 129.4 MB | 12 / 138.8 MB | older-adult T1w (82 years), three-echo BOLD, FLAIR |
| [openneuro-ds000256](openneuro-ds000256.md) | PDDL-1.0 | 13 / 212.9 KB | – | 10 / 87.7 MB | 23 / 87.9 MB | a 7.5-year-old: three rest runs of graded head motion, low-quality T1w, T2w |
| [openneuro-ds002422](openneuro-ds002422.md) | CC0-1.0 | 8 / 8.4 KB | – | 10 / 132.7 MB | 18 / 132.7 MB | 1.5 T (Siemens Avanto), a 75-year-old: MPRAGE, rest and slab task BOLD, phase differences |
| [openneuro-ds004173](openneuro-ds004173.md) | CC0-1.0 | 6 / 24.9 KB | – | 3 / 34.7 MB | 9 / 34.7 MB | one T1w three times: still, slight and strong head motion (a 64.6-year-old) |
| [openneuro-ds005003](openneuro-ds005003.md) | CC0-1.0 | 5 / 10.4 KB | – | 5 / 37.7 MB | 10 / 37.7 MB | a 70 mL frontal oligodendroglioma: T1w, thick-slice T2w, rest and motor BOLD |
| [openneuro-ds004884](openneuro-ds004884.md) | CC0-1.0 | 10 / 20.5 KB | – | 5 / 50.7 MB | 15 / 50.7 MB | a chronic stroke with its manual lesion mask (on the T2w), sparse and rest BOLD |

### NIfTI header edge cases found in real datasets

| Collection | Licence | smoke | standard | full | Total | Provides |
|---|---|---:|---:|---:|---:|---|
| [openneuro-ds000002](openneuro-ds000002.md) | PDDL-1.0 | 2 / 487.5 KB | – | – | 2 / 487.5 KB | An image with no orientation at all (qform_code = sform_code = 0) |
| [openneuro-ds000122](openneuro-ds000122.md) | PDDL-1.0 | 2 / 1.8 KB | 1 / 33.7 MB | – | 3 / 33.7 MB | A brain BOLD whose qform quaternion nibabel rejects |
| [openneuro-ds000217](openneuro-ds000217.md) | CC0-1.0 | 2 / 939.8 KB | 1 / 6.7 MB | – | 3 / 7.7 MB | qform-only headers (sform_code 0) in sagittal PIR and PLS storage orders |
| [openneuro-ds000218](openneuro-ds000218.md) | CC0-1.0 | 2 / 543 B | 1 / 5.1 MB | – | 3 / 5.1 MB | qform and sform both valid (codes 1/1) but describing different orientations |
| [openneuro-ds000221](openneuro-ds000221.md) | CC0-1.0 | 2 / 20.3 KB | – | – | 2 / 20.3 KB | A tiny big-endian, sform-less uint8 mask |
| [openneuro-ds000222](openneuro-ds000222.md) | CC0-1.0 | 2 / 830 B | 2 / 20.3 MB | – | 4 / 20.3 MB | Rare storage orientations (ASR) and extreme obliquity (~43 degrees) |
| [openneuro-ds000240](openneuro-ds000240.md) | CC0-1.0 | 2 / 5.6 KB | 1 / 8.5 MB | – | 3 / 8.5 MB | A 4D series without a time step in the header (pixdim[4] = 0) |
| [openneuro-ds000241](openneuro-ds000241.md) | CC0-1.0 | 1 / 1.3 KB | 1 / 5.9 MB | – | 2 / 5.9 MB | Extreme scaling (scl_slope 31, scl_inter ~1e6) on int16 data |
| [openneuro-ds000248](openneuro-ds000248.md) | CC0-1.0 | 2 / 1.9 KB | 1 / 4.3 MB | – | 3 / 4.3 MB | sform-only header on FreeSurfer-conformed, scaled uint8 data |
| [openneuro-ds000258](openneuro-ds000258.md) | CC0-1.0 | 4 / 1.7 KB | 2 / 37.2 MB | – | 6 / 37.2 MB | Real big-endian NIfTI files: a 3D T1w and a 4D BOLD |
| [openneuro-ds001547](openneuro-ds001547.md) | CC0-1.0 | 1 / 1.4 KB | 1 / 3.6 MB | – | 2 / 3.6 MB | An uncompressed statistic map with intent_code NIFTI_INTENT_ZSCORE |
| [openneuro-ds001972](openneuro-ds001972.md) | CC0-1.0 | 1 / 711 B | 1 / 2.1 MB | – | 2 / 2.1 MB | A coronal-like LIP slab, ~43 degrees oblique, stored as 4D with one volume |
| [openneuro-ds002155](openneuro-ds002155.md) | CC0-1.0 | 2 / 152.5 KB | 1 / 12.7 MB | – | 3 / 12.9 MB | A 329 KB header extension before the voxel data |
| [openneuro-ds002169](openneuro-ds002169.md) | CC0-1.0 | 1 / 375 B | 1 / 12.5 MB | – | 2 / 12.5 MB | IPL storage orientation (first axis inferior) |
| [openneuro-ds002207](openneuro-ds002207.md) | CC0-1.0 | 1 / 456 B | 1 / 7.7 MB | – | 2 / 7.7 MB | qform and sform with the same rotation but origins ~72 mm apart |
| [openneuro-ds002543](openneuro-ds002543.md) | CC0-1.0 | 1 / 1.1 KB | 1 / 5.3 MB | – | 2 / 5.3 MB | Philips T1w whose qform and sform differ by axis sign flips |
| [openneuro-ds002711](openneuro-ds002711.md) | CC0-1.0 | 1 / 1.4 KB | 1 / 15.7 MB | – | 2 / 15.7 MB | Uncompressed GE FLAIR with qform-only geometry |
| [openneuro-ds002738](openneuro-ds002738.md) | CC0-1.0 | 2 / 2.0 KB | 2 / 7.3 MB | – | 4 / 7.3 MB | float64 data and a real 5D image |
| [openneuro-ds003012](openneuro-ds003012.md) | CC0-1.0 | 2 / 246.9 KB | – | – | 2 / 246.9 KB | int32 data type in a real file |
| [openneuro-ds003020](openneuro-ds003020.md) | CC0-1.0 | 3 / 11.5 KB | – | – | 3 / 11.5 KB | A truncated uncompressed NIfTI as published (negative test) |
| [openneuro-ds003345](openneuro-ds003345.md) | CC0-1.0 | 2 / 3.0 KB | 1 / 41.8 MB | – | 3 / 41.8 MB | A GE BOLD whose TR is stored in milliseconds |
| [openneuro-ds003763](openneuro-ds003763.md) | CC0-1.0 | 3 / 69.7 KB | – | – | 3 / 69.7 KB | A truncated gzip stream as published (negative test) |
| [openneuro-ds003990](openneuro-ds003990.md) | CC0-1.0 | 2 / 1.6 KB | 1 / 1.8 MB | – | 3 / 1.8 MB | A placeholder qform (identity) next to the real geometry in the sform |
| [openneuro-ds004199](openneuro-ds004199.md) | CC0-1.0 | 2 / 7.5 KB | – | – | 2 / 7.5 KB | A label image with intent_code NIFTI_INTENT_LABEL |
| [openneuro-ds004856](openneuro-ds004856.md) | CC0-1.0 | 2 / 2.1 KB | 1 / 5.2 MB | – | 3 / 5.2 MB | Philips MPRAGE with extreme scaling (scl_slope 35, scl_inter ~1.16e6) |
| [openneuro-ds005143](openneuro-ds005143.md) | CC0-1.0 | 4 / 84.0 KB | – | – | 4 / 84.0 KB | A quaternion that nibabel rejects (b^2+c^2+d^2 slightly above 1) |
| [openneuro-ds005371](openneuro-ds005371.md) | CC0-1.0 | 2 / 1.8 KB | 1 / 3.7 MB | – | 3 / 3.7 MB | NIfTI-2 with complex128 data, 7 dimensions and a NIfTI-MRS extension |
| [openneuro-ds006248](openneuro-ds006248.md) | CC0-1.0 | 2 / 2.8 KB | 1 / 6.8 MB | – | 3 / 6.8 MB | Uncompressed clinical coronal acquisition with thick slices |
| [openneuro-ds007694](openneuro-ds007694.md) | CC0-1.0 | 3 / 6.4 KB | – | – | 3 / 6.4 KB | A 4.7 KB NIfTI-2 with complex64 data |
| [openneuro-ds008719](openneuro-ds008719.md) | CC0-1.0 | 2 / 2.3 KB | 1 / 2.4 MB | – | 3 / 2.4 MB | sform-only header with unspecified units (xyzt_units 0) |


## Selection rationale
The set has three jobs: unit tests of readers and writers, parity checks against nibabel, ITK/ANTs and fMRIPrep, and performance benchmarks. Each collection fills one gap.

- **Reader reference files.**
  - [nibabel-testdata](nibabel-testdata.md) holds the files nibabel's own tests use. Taken from nibabel 5.3.2, the version locked in fMRIPrep's `pixi.lock` (its container environment).
  - [itk-testdata](itk-testdata.md) holds the inputs of ITK's NIfTI/Analyze ImageIO tests at ITK v5.4.7, the version ANTs 2.6 builds against. It adds what nibabel lacks: real Analyze `.hdr`/`.img` pairs in both byte orders, gzip-compressed pairs, and qform/sform variants that ITK interprets differently from nibabel.
- **fMRIPrep parity.**
  - [ds000005](openneuro-ds000005.md) is fMRIPrep's main test dataset.
  - [its published fMRIPrep outputs](openneuro-derivatives-ds000005-fmriprep.md) are the reference outputs: masks, segmentation, transforms, boldref, preprocessed BOLD and confounds. The FreeSurfer outputs shipped with them supply real MGZ/MGH files and LTA/XFM transforms.
  - [ds000210](openneuro-ds000210.md) is the multi-echo dataset of fMRIPrep's CI.
  - The templates fMRIPrep uses come from TemplateFlow: [MNI152NLin2009cAsym](templateflow-MNI152NLin2009cAsym.md) and [OASIS30ANTs](templateflow-OASIS30ANTs.md).
- **Susceptibility distortion correction.** Every fieldmap flavour is covered:
  - Phase difference and two-phase: [ds001600](openneuro-ds001600.md).
  - Direct fieldmap (GE B0 map in Hz): [ds005752](openneuro-ds005752.md).
  - Clean PEPOLAR, on two vendors: [ds006736](openneuro-ds006736.md) (Siemens) and [ds005040](openneuro-ds005040.md) (Philips).
  - The 7 T phasediff in [ds005454](openneuro-ds005454.md) is linked by `B0FieldIdentifier`/`B0FieldSource` instead of `IntendedFor`, and the ds005752 fieldmap has no link at all.
- **Acquisitions.**
  - Multiband with sbref: [ds006010](openneuro-ds006010.md) and [ds003452](openneuro-ds003452.md).
  - 7 T: [ds005454](openneuro-ds005454.md).
  - Single-band with complete slice timing: [ds000117](openneuro-ds000117.md).
  - Vendors: Siemens (most), GE (ds005752, ds002711, ds003345) and Philips (ds005040, ds002543, ds004856).
- **Populations.**
  - A 3.5-year-old child: [ds000228](openneuro-ds000228.md).
  - An 82-year-old adult with atrophy: [ds003592](openneuro-ds003592.md).
- **Header edge cases from real data.** To find these, the headers of 9,702 NIfTI files in 1,152 public OpenNeuro datasets were probed with HTTP range requests. The smallest clean real example of each unusual property was kept (see the table below), one collection per dataset.

### Benchmarks (tier `full`, tag `benchmark`)
| Benchmark | File | Shape | Compressed |
|---|---|---|---:|
| Long multiband BOLD (≥ 500 volumes) | `openneuro/ds003452/…_task-Cuedts_acq-mb4AP_run-1_bold.nii.gz` (+ its sbref) | 90×90×60×**650**, 2.4 mm, TR 1.2 s, multiband 4 | 467 MB |
| High-resolution BOLD at 7 T | `openneuro/ds005454/sub-16/func/sub-16_task-rest_bold.nii.gz` | 160×160×96×280, 1.4 mm, multiband 4 | 607 MB |
| High-resolution anatomical (≤ 0.8 mm) | `openneuro/ds005454/sub-16/anat/sub-16_acq-mp2rage_T1w.nii.gz` (7 T MP2RAGE); `openneuro/ds003452/…/anat/sub-f1031ax_ses-wave1bas_T1w.nii.gz` (3 T) | 224×272×288 at 0.8 mm; 208×300×320 at 0.8 mm | 25 MB; 23 MB |
| Typical single-band BOLD | `openneuro/ds000005/sub-01/func/sub-01_task-mixedgamblestask_run-03_bold.nii.gz` | 64×64×34×240, 3.125×3.125×4 mm, TR 2 s | 39 MB |

## Property coverage
These properties are read from the files themselves; `catalog/index.json` has them per file. The numbers count the 157 NIfTI/Analyze headers in the real-data collections.

| Property | Covered by |
|---|---|
| Header formats | NIfTI-1 single file (146 files); NIfTI-2 single file (3: `example_nifti2.nii.gz` and two NIfTI-MRS files); NIfTI-1/NIfTI-2 pair headers `ni1`/`ni2` (nibabel); Analyze 7.5 (6 headers, with `.img`/`.img.gz`) |
| Byte order | Big-endian in 9 files: nibabel `anatomical.nii` and the `*_anat_moved.nii` files, `analyze.hdr`; ITK `BigEndian*`; ds000258 T1w and 4D BOLD; ds000221 mask |
| Data types | int16 (96), float32 (28), uint8 (16), float64 (9: ds000210 T1w, ds002738 sbref, ITK SmallVoxels, ...), uint16 (4: ds006010, ds003452 sbref, ds003020), int32 (2: ds003012, ds003763), complex64 (ds007694), complex128 (ds005371). MGH: uint8, int16, int32, float32 |
| Scaling (raw scl_slope/scl_inter) | Scanner/converter rescaling of anatomicals (ds001600, ds006010, ds005454, ds003452, ds000228, ds000217, ds000258, …) and of Philips EPI (ds005040, slope ~48); extreme scaling (ds000241 slope 31 / inter 1.0e6; ds004856 slope 35 / inter 1.16e6; ds005040 inter 55592); scaled uint8 (TemplateFlow res-02 mask, ds000248, ITK SlopeInterceptUCHAR, nibabel tutorial images); slope 0 meaning "no scaling" (ds000005 inplaneT2, ds000210, ITK SmallVoxels, ds004199) |
| qform_code / sform_code | 1/1, 2/2, 4/4, 1/2, 2/1, 1/0 (7 files), 0/1 (5), 0/2 (4), **0/0** (ds000002) |
| qform ≠ sform | Orientation disagrees: ds000218 (ASL vs LAS), ds002543 (RPS vs LAS). Identity qform: ds003990. Origin offset of 72 mm: ds002207. Different spacing: ITK ChickenEgg. Non-orthogonal sform: ITK `NonOrthoSform`, `SmallVoxelsNonOrthoSform`. Quaternion nibabel rejects: ds005143, ds000122 |
| Obliquity | 58 oblique files. Strongest: ds001972 and ds000222 (~0.75 rad), then ds000228 (0.56), ds000117 (0.46), ds003452 (0.44), ITK LPSLabels (0.40) |
| Storage orientation | 14 distinct axis codes: RAS, LAS, LPS, LAI, PIR, PLS, ASR, PSR, LIA, PIL, LIP, IPL, LPI, RPI |
| Dimensionality | 2D (ITK r16/r64), 3D, 4D, **5D** (ds002738), **7D** (ds005371). Singleton trailing dimensions (ds000210 T1w, ds001972, ds005143); unused dim slots set to 0 (ds000258) |
| Compression and layout | `.nii.gz` (141), uncompressed `.nii` (nibabel, ds006248, ds002711, ds001547, ds003020), `.hdr`+`.img`, `.hdr`+`.img.gz` (ITK), MGZ and uncompressed MGH |
| Extensions and vox_offset | Comment (ecode 6), AFNI XML (ecode 4: ds000210, ds002169, ds003592, ds005752), dcmstack JSON (ecode 0, 329 KB: ds002155), NIfTI-MRS (ecode 44) |
| Units | xyzt_units 10 (mm, s), 2 (mm only), 18 (mm, ms: ds003345 TR = 2000), 19 (µm, ms: ITK), 0 (unknown: ds008719, nibabel `standard.nii.gz`); pixdim[4] = 0 in a 4D series (ds000240) |
| Intent codes | NIFTI_INTENT_ZSCORE (ds001547), NIFTI_INTENT_LABEL (ds004199), CIFTI: see Exclusions |
| Malformed real files | Truncated `.nii` (ds003020), truncated `.nii.gz` (ds003763), header-only `.hdr` files (nibabel), `.hdr` + `.img.gz` pairs nibabel cannot open (ITK) |
| BIDS metadata situations | Inheritance-only sidecars (ds000005, ds000210); `IntendedFor` (ds001600, ds006736, ds005040); `B0FieldIdentifier` (ds005454); no link (ds005752); multi-echo; multiband SliceTiming; GE `PhaseEncodingPolarityGE`; 36–150 KB sidecars (ds000117, ds000228, ds002155) |
| Transforms | ANTs/ITK composite `.h5`, ITK text affines, FreeSurfer `.lta`, MNI `.xfm` (all in openneuro-derivatives-ds000005-fmriprep) |

## Tags
Tags follow the README vocabulary, extended where needed:

| Kind | Tags |
|---|---|
| Format | `nifti`, `analyze`, `mgh`, `json`, `tsv`, `text`, `transform` |
| Modality | `anat`, `func`, `fmap`, `perf`, `mrs`, `template`, `mask`, `dseg`, `probseg`, `boldref`, `confounds`, `derivative` |
| BIDS suffix | `T1w`, `T2w`, `T2starw`, `inplaneT1`, `inplaneT2`, `bold`, `sbref`, `epi`, `phasediff`, `phase1`, `phase2`, `magnitude`, `magnitude1`, `magnitude2`, `fieldmap`, `asl` |
| Acquisition / population | `multi-echo`, `multiband`, `7T`, `pediatric`, `older-adult` |
| Purpose | `real`, `edge-case`, `malformed`, `benchmark`, `panel` (the [data panel](../panel.md): every tool is validated and shown on these files) |

## Exclusions, substitutions and gaps
- **`tpl-MNI152NLin6Asym` excluded.** It is FSL's MNI152 template. It has no licence file, and its upstream copy is under the FSL licence. [templateflow-MNI152Lin](templateflow-MNI152Lin.md) replaces it with the same 91×109×91 2 mm grid. fMRIPrep derivatives in that space (AROMA, the 6Asym `.h5`) were also left out.
- **No res-02 `label-brain_probseg`.** `tpl-MNI152NLin2009cAsym_res-02_label-brain_probseg` does not exist upstream. The res-02 GM/WM/CSF probability maps are used instead.
- **No Analyze pairs or `.mgh` in nibabel.** nibabel 5.3.2's `tests/data` has neither. Pairs come from ITK, and real `.mgh`/`.mgz` files come from the PDDL FreeSurfer outputs of ds000005.
  - ITK's own MGH test files were rejected: the `itkMGHImageIO` repository has no licence, and the image origin is undocumented.
- **`row_major.dconn.nii` left out.** This nibabel CIFTI-2 file is excluded only because `python -m larmorx_testdata index` crashes on CIFTI images (see the tooling notes below).
- **No direct fieldmap in ds001600.** The direct-fieldmap case comes from ds005752. ds001771 has one, but it was rejected for its non-commercial licence (CC BY-NC-SA 4.0); so was ds000174 (CC BY-NC 4.0). Datasets whose fieldmap was computed with FSL/TOPUP were also avoided.
- **ds001600's PEPOLAR pair is unclean.** Its geometries are mismatched, so ds006736 and ds005040 provide clean PEPOLAR cases.
- **Not found in real CC0/PDDL data:**
  - A human image with qfac = 0.
  - A complex-valued *image*: only NIfTI-MRS spectra are complex.
  - An intact brain BOLD with TR in ms under 40 MB (ds003345 is 42 MB).

  The synthetic generator is the place for these.
- **Licences that needed a decision:**
  - **ds005454.** `dataset_description.json` says CC0, but the LICENSE file is CC BY 4.0. Recorded as CC-BY-4.0.
  - **ds001600.** Declares CC-BY-SA, while OpenNeuro's default is CC0. Recorded as CC-BY-SA.
  - **itk-testdata.** Apache-2.0 by inclusion in the ITK release: there is no data-specific statement.
  - **OASIS30ANTs.** CC BY 4.0, so attribution is required.
  - **PDDL datasets.** ds000005, ds000210, ds000002 and ds000122, plus the derivatives, are under PDDL; its acknowledgement requests are not binding.
- **Datasets skipped for missing `License` fields:** ds000200, ds000116, ds000237, ds001740.

## Caveats
- **Pairs in the cache.** The download cache stores files by content hash, one directory per file. A `.hdr` and its `.img` are therefore not side by side after `td.get()`. A test must copy or symlink both into one directory with their catalog names before reading the pair.
- **Pinned URLs can still disappear.**
  - TemplateFlow (Nov 2025) and OpenNeuroDerivatives (June 2025) re-uploaded their S3 buckets, and older `versionId`s now return 404. The current `versionId`s may meet the same fate, so those collections list the unpinned S3 URL as a fallback. The SHA-256 remains the integrity anchor.
  - About 400 pinned OpenNeuro S3 URLs found during the survey returned 403 or 404, and ds001168/ds000232 serve empty objects. No such file is in the catalog. On 2026-10-09, every primary URL was downloaded in full and hash-checked. Every fallback URL (343) was also checked: its first 256 KiB, or the whole file when smaller, matched the verified bytes.
- **Upstream content not edited.** The two truncated files (ds003020, ds003763) and the duplicated BOLD files of ds001600 are exactly what upstream publishes.

## Tooling notes
While the catalog was built, the first version of `src/larmorx_testdata` had five bugs:

1. scaling and `vox_offset` were read from nibabel's in-memory header, which resets them;
2. CIFTI-2 files crashed the indexer;
3. gzip was detected by the file name, so misnamed files crashed it;
4. MGH files were not described;
5. a failed download leaked a file descriptor and restarted from zero.

The indexer and the downloader were rewritten before the first commit (1059ecb):
- it reads the raw header bytes;
- it detects gzip by its magic number;
- it describes MGH files, catches malformed files and records formats it does not describe (transforms) as `other`;
- downloads resume.

`catalog/index.json` now covers every collection, the synthetic ones included.
