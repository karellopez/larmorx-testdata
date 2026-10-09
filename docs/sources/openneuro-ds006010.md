# openneuro-ds006010

The **multiband BOLD with an `_sbref`** of the set. It is one run from a CMRR multiband EPI acquisition (`cmrr_mbep2d_bold`, multiband 3) on a Siemens Prisma, with the single-band reference image that the scanner saves alongside it. fMRIPrep uses the sbref as the BOLD reference when it is present, so this case tests a different code path from averaging volumes.

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds006010/versions/1.0.1> |
| Version | snapshot `1.0.1`, dataset git commit `f5e79b03e0904f02702bba4c29ac533a63132442` |
| URLs | S3 object versions pinned to the snapshot, with OpenNeuro object endpoints as fallback |
| Integrity | SHA-256 in the catalog; it matches the `SHA256E` git-annex keys |
| Retrieved | 2026-10-09 |
| Licence | **CC0-1.0** |
| Catalog | [`catalog/openneuro-ds006010.toml`](../../catalog/openneuro-ds006010.toml) |

## Licence evidence
`dataset_description.json` in snapshot 1.0.1, which is included, says `"License": "CC0"`.

## Citation
Sablé-Meyer M, Benjamin L, Potier Watkins C, He C, Pajot M, Morfoisse T, Al Roumi F, Dehaene S. *A geometric shape regularity effect in the human brain: fMRI dataset*. OpenNeuro ds006010, version 1.0.1. doi:10.18112/openneuro.ds006010.v1.0.1

## Selection
- **Run.** Adult subject `sub-206`, `task-category_run-01`. Its BOLD is 113 MB, so it fits the `standard` tier. The research step screened about 150 OpenNeuro datasets for BOLD runs with a matching sbref, and this was the only clean CMRR run with multiband factor ≥ 3 below about 150 MB.
- **Files.**
  - The BOLD, in `standard`.
  - The sbref, in `smoke`: 1 MB, a real 3D EPI reference.
  - The T1w, so the run can go through a whole pipeline.
  - All sidecars.
- **Not included.**
  - The subject's AP/PA spin-echo EPIs. Their sidecars have neither `IntendedFor` nor `B0FieldIdentifier`, so no BIDS app would associate them with the run.
  - `events.tsv`.

## Real-world properties worth knowing
- **Unsigned data type.** The BOLD and sbref are **uint16**, while most datasets use int16. The data type even varies between subjects of this dataset.
- **Multiband slice timing.** SliceTiming has 23 unique times for 69 slices. The sbref sidecar lists 69 unique times, because the sbref is acquired single-band.
- **Geometry.** The BOLD is oblique (~0.14 rad) and stored LAS, with `PhaseEncodingDirection` `j`.
- **T1w.** The T1w is scaled int16 and was defaced with pydeface.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 5 | 1.1 MB |
| standard | 2 | 121.3 MB |
| **total** | **7** | **122.4 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds006010/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds006010.toml`](../../catalog/openneuro-ds006010.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 2.4 KB | BIDS dataset description; License 'CC0'. |
| `sub-206/anat/sub-206_T1w.nii.gz` | standard | 7.6 MB | 1 mm T1w (MPRAGE, Siemens Prisma, 160x240x256, int16 scaled with scl_slope 0.0186/scl_inter 608, RAS; defaced) so the multiband run can go through a whole pipeline. |
| `sub-206/anat/sub-206_T1w.json` | smoke | 1.9 KB | Sidecar of the T1w. |
| `sub-206/func/sub-206_task-category_run-01_bold.nii.gz` | standard | 113.7 MB | CMRR multiband BOLD (MultibandAccelerationFactor 3; 96x96x69x113 at 2 mm, TR 1.81 s, oblique ~0.14 rad, LAS) stored as **uint16**: multiband slice timing (23 unique times for 69 slices) and an unsigned data type. |
| `sub-206/func/sub-206_task-category_run-01_bold.json` | smoke | 3.0 KB | Per-run sidecar: MultibandAccelerationFactor 3, SliceTiming with repeated times, PhaseEncodingDirection j, TotalReadoutTime 0.0646 s, cmrr_mbep2d_bold. |
| `sub-206/func/sub-206_task-category_run-01_sbref.nii.gz` | smoke | 1.1 MB | Single-band reference of the multiband run (96x96x69 uint16, same grid): the high-contrast image fMRIPrep uses as the BOLD reference instead of averaging volumes. |
| `sub-206/func/sub-206_task-category_run-01_sbref.json` | smoke | 2.9 KB | Sidecar of the sbref (69 unique slice times: acquired single-band). |
