# nibabel-testdata

nibabel's own NIfTI-1, NIfTI-2, Analyze and MGH test files, taken from the release that fMRIPrep uses: nibabel 5.3.2 is the version locked in fMRIPrep's `pixi.lock` (its container environment). They are small, hand-made or SPM/FSL-written files that nibabel's test suite already relies on, so larmorx can check its reader against nibabel on exactly the inputs nibabel was designed around.

| | |
|---|---|
| Origin | <https://github.com/nipy/nibabel>, directory `nibabel/tests/data/` (plus `doc/source/downloads/`) |
| Version | tag `5.3.2`, commit `7b5060e4bb105ed0c08c203db3dc5cf536d9c2aa` (resolved with `git ls-remote --tags https://github.com/nipy/nibabel`: `refs/tags/5.3.2^{}`) |
| URLs | `https://raw.githubusercontent.com/nipy/nibabel/<commit>/<path>` (pinned by commit) |
| Retrieved | 2026-10-09 |
| Licence | **MIT** |
| Catalog | [`catalog/nibabel-testdata.toml`](../../catalog/nibabel-testdata.toml) |

## Licence evidence
nibabel's `COPYING` file at that commit: *"The nibabel package, including all examples, code snippets and attached documentation is covered by the MIT license."* The third-party data listed in `COPYING` (Philips PAR/REC files under PDDL, and `doc/source/someone.nii.gz` derived from the MNI ICBM 2009a template) are not part of this collection.

## Citation
Brett M, Markiewicz CJ, Hanke M, et al. *nibabel*, version 5.3.2. Zenodo. <https://doi.org/10.5281/zenodo.591597>

## Selection
Every NIfTI, Analyze and MGH file in `nibabel/tests/data/` at the tag, plus the two images of nibabel's coordinate-systems tutorial. Everything is in the `smoke` tier (0.8 MB in total).

- **Excluded: `row_major.dconn.nii`.** This is a 1.9 KB CIFTI-2 file (NIfTI-2 with intent 3001 and a CIFTI extension), so it is relevant. It is left out only because `python -m larmorx_testdata index` crashes on it. nibabel loads it as a `Cifti2Image`, whose header has no `get_data_dtype()` and whose image has no `.affine`. This is a tooling bug in `src/larmorx_testdata/index.py`; add the file once the indexer handles CIFTI.
- **Header-only files.** `analyze.hdr`, `nifti1.hdr` and `nifti2.hdr` have no `.img` in nibabel, so they test header parsing only.
- **Other formats skipped.** PAR/REC, MINC, ECAT, DICOM, AFNI BRIK/HEAD and the streamline files are not NIfTI, Analyze or MGH.

## What these files cover
- **NIfTI versions and variants:**
  - NIfTI-1 single file (`n+1`)
  - NIfTI-2 single file (`n+2`, 540-byte header)
  - NIfTI-1 and NIfTI-2 pair headers (`ni1`, `ni2`)
  - Analyze 7.5 / SPM2 headers
- **Byte order:** little- and big-endian, the latter in `anatomical.nii`, the two `*_anat_moved.nii` files and `analyze.hdr`.
- **Data types:**
  - int16, float32 (big-endian), uint8
  - MGH float32
- **Scaling:**
  - `functional.nii`: scl_slope 0.0754, scl_inter 3100.8
  - the tutorial images: scaled uint8
- **qform/sform codes:**
  - 1/1, 2/2, 4/4
  - 0/2 (`standard.nii.gz`)
- **Extensions:** comment extensions that push vox_offset to 416 or 608.
- **Units:** xyzt_units 0 (unknown), and a TR stored as 2000 with "seconds" units.
- **Orientation:**
  - obliquity of about 0.16 to 0.3 rad
  - LAS and RAS storage
- **MGH:** an MGH file with non-normalised direction cosines.
- **Resampling reference:** an SPM-resampled image (`resampled_anat_moved.nii`) to compare resampling against.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 13 | 819.1 KB |
| **total** | **13** | **819.1 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`nibabel/`). SHA-256, URLs and tags are in [`catalog/nibabel-testdata.toml`](../../catalog/nibabel-testdata.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `tests/data/analyze.hdr` | smoke | 348 B | Analyze 7.5 (SPM2 flavour) header only, big-endian, 91x109x91x1 uint8 at 2 mm, LAS. nibabel ships no .img for it: a header-parsing case (shape, byte order, SPM origin) where data access must fail cleanly. |
| `tests/data/anatomical.nii` | smoke | 68.0 KB | NIfTI-1 single file, BIG-endian int16, 33x41x25 at 2 mm, qform=sform=2 (aligned), LAS (qfac -1), SPM-normalised anatomical; the source image of the moved/resampled pair below. |
| `tests/data/functional.nii` | smoke | 43.2 KB | NIfTI-1 single file, little-endian int16 4D (17x21x3x20, 4x4x8 mm, TR 2 s) with real scaling (scl_slope 0.0754, scl_inter 3100.8), qform=sform=2, LAS: scaled 4D read path. |
| `tests/data/reoriented_anat_moved.nii` | smoke | 48.4 KB | NIfTI-1, big-endian float32, 21x26x22 at 4 mm, RAS (qfac +1), qform=sform=2: anatomical with a rotated/translated affine (make_moved_anat.py) re-oriented to RAS. |
| `tests/data/resampled_anat_moved.nii` | smoke | 4.6 KB | NIfTI-1, big-endian float32, 17x21x3 at 4x4x8 mm, LAS: SPM's resampling of the moved anatomical onto the functional grid (resample_using_spm.m), i.e. an external reference output for resampling parity. |
| `tests/data/example4d.nii.gz` | smoke | 346.5 KB | Gzipped NIfTI-1 4D (128x96x24x2 int16) written by FSL 3.3: two NIfTI extensions (code 6, comment) so vox_offset is 416, dim_info 57, qform=sform=1, oblique (~0.16 rad), LAS; pixdim[4] = 2000 with xyzt_units 10 (seconds): a real TR-units inconsistency. |
| `tests/data/example_nifti2.nii.gz` | smoke | 21.2 KB | Gzipped NIfTI-2 single file (540-byte header, magic n+2), 32x20x12x2 int16 with two comment extensions (vox_offset 608), oblique, qform=sform=1: the NIfTI-2 counterpart of example4d. |
| `tests/data/nifti1.hdr` | smoke | 352 B | NIfTI-1 pair header (magic ni1) only, 91x109x91 int16 at 2 mm, qform=sform=4 (MNI), LAS; no .img is distributed: header parsing of the two-file NIfTI-1 variant. |
| `tests/data/nifti2.hdr` | smoke | 544 B | NIfTI-2 pair header (magic ni2, 540 bytes) only, same geometry as nifti1.hdr: header parsing of the two-file NIfTI-2 variant. |
| `tests/data/standard.nii.gz` | smoke | 143 B | Tiny gzipped NIfTI-1 mask (4x5x7 uint8, 1x3x2 mm) generated by gen_standard.py: qform_code 0 with sform_code 2 (sform only) and xyzt_units 0 (unknown units). |
| `tests/data/test.mgz` | smoke | 680 B | Gzipped MGH (3x4x5x2 float32, big-endian as MGH always is) whose direction-cosine matrix Mdc = [[1,2,3],[2,3,1],[3,1,2]] is neither unit-norm nor orthogonal (readers must normalise; nibabel yields an oblique SAR affine), with TR 2 ms and FoV 3 in the scan-parameter footer: compact MGZ reader test. |
| `doc/source/downloads/someones_epi.nii.gz` | smoke | 93.8 KB | nibabel's coordinate-systems tutorial EPI (53x61x33 at 3 mm, uint8 with scaling slope 0.377/inter 7.74, qform=sform=4, oblique ~0.3 rad, RAS). |
| `doc/source/downloads/someones_anatomy.nii.gz` | smoke | 191.4 KB | nibabel's coordinate-systems tutorial anatomical (57x67x56 at 2.75 mm, uint8 scaled, qform=sform=4, RAS); pairs with someones_epi for affine/coordinate tests. |
