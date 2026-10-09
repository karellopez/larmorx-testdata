# itk-testdata

These are the input files of ITK's NIfTI and Analyze ImageIO tests, at the ITK release that ANTs 2.6 builds against. The collection exists for two reasons:

- **It fills a gap in nibabel 5.3.2.** nibabel's test data has no Analyze `.hdr`/`.img` pair, so nothing there tests reading actual Analyze image data. It also has no gzip-compressed pair.
- **It gives ITK parity cases.** ITK sometimes reads the same header differently from nibabel: when qform and sform disagree, when the sform is non-orthogonal, and with xyzt_units. These files are the cases ITK itself is tested on.

| | |
|---|---|
| Origin | <https://github.com/InsightSoftwareConsortium/ITK>: `Testing/Data/Input/` and `Modules/IO/NIFTI/test/Input/` (CMake ExternalData content links, `*.cid`) |
| Version | tag `v5.4.7`, commit `4c49df934c316ff87dbbd971b89e63df6bbd1836`; each `.cid` file was read at that commit |
| URLs | `https://insightsoftwareconsortium.github.io/ITKTestingData/CID/<cid>` (ITK's official ExternalData mirror), with the public IPFS gateways `https://ipfs.filebase.io/ipfs/<cid>` (one of the mirrors listed in ITK's `CMake/ITKExternalData.cmake`) and `https://gateway.pinata.cloud/ipfs/<cid>` as fallbacks |
| Integrity | Every CID is a CIDv1 of type raw with a sha2-256 multihash, so its digest *is* the file's SHA-256. This was checked for all 27 files. |
| Retrieved | 2026-10-09 |
| Licence | **Apache-2.0** (see the caveat below) |
| Catalog | [`catalog/itk-testdata.toml`](../../catalog/itk-testdata.toml) |

## Licence evidence and caveat
- **The licence that covers the files.** ITK's `LICENSE` is Apache-2.0. Its `NOTICE` reads: *"The copyright of the Insight Toolkit (ITK) is held by: Copyright 1999-2019 Insight Software Consortium, Copyright 2020-present NumFOCUS. This software is distributed under the Apache 2.0 License."*
- **How the files are released.** They are part of ITK's official release: the GitHub release `v5.4.7` ships `InsightData-5.4.7.tar.gz`, the testing-data tarball, next to `InsightToolkit-5.4.7.tar.gz`.
- **Caveat.** No file states a licence for the test data on its own. Neither the `ITKTestingData` mirror repository nor the contribution guide says anything about data licensing. This collection therefore relies on the data being distributed as part of the Apache-2.0 toolkit.
- **What to do if that is not enough.** If a reviewer judges this insufficient, this whole collection can be dropped without affecting the others.
- **MGH files excluded.** ITK's MGH test files (`T1.mgz`, `T1_uncompresed.mgh`, `T1_longname.mgh.gz` in the `itkMGHImageIO` remote module) were left out on purpose. That repository has no LICENSE file, and the image origin is undocumented. Real MGZ and MGH files come instead from the PDDL-licensed FreeSurfer outputs in `openneuro-derivatives-ds000005-fmriprep`.

## Citation
McCormick M, Liu X, Jomier J, Marion C, Ibanez L. ITK: enabling reproducible research and open science. *Front Neuroinform* 8:13 (2014). doi:10.3389/fninf.2014.00013. Insight Toolkit v5.4.7.

## Notes for users
- **Pairs and the download cache.** Downloaded files are stored by content hash, one directory per file. A `.hdr` and its `.img` therefore do **not** end up side by side in the cache. To read a pair, copy or symlink both files (`td.get(...)`) into one temporary directory with their catalog names.
- **Duplicate bytes.** Some files are identical copies under different names:
  - `LittleEndian.hdr`, `LittleEndianZ.hdr` and `LittleEndianCompressed.hdr` are the same file.
  - `BigEndian.hdr` = `BigEndianCompressed.hdr`.
  - `BigEndian.img` = `BigEndianCompressed.img`.

  ITK keeps them so that each pair is self-contained, and so does this catalog.
- **Data zeroed or labels only.** Several files have their voxel data zeroed for anonymity (`ChickenEgg-zeros`, `itkNiftisform2DirectionDef`, `SmallVoxels*`) or hold labels only (`LPSLabels*`). They are header and geometry tests, not intensity tests.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 27 | 437.5 KB |
| **total** | **27** | **437.5 KB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`itk/`). SHA-256, URLs and tags are in [`catalog/itk-testdata.toml`](../../catalog/itk-testdata.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `Testing/Data/Input/LittleEndian.hdr` | smoke | 348 B | Analyze 7.5 pair: 6x6x8 float32 phantom (values 16-240), 1 mm, LAS, little-endian; header of the uncompressed pair LittleEndian.hdr/.img. |
| `Testing/Data/Input/LittleEndian.img` | smoke | 1.2 KB | Image file (raw float32 LE voxels) of the LittleEndian pair. |
| `Testing/Data/Input/BigEndian.hdr` | smoke | 348 B | Analyze 7.5 pair: 6x6x8 float32 phantom (values 16-240), 1 mm, LAS, BIG-endian; header of the uncompressed pair BigEndian.hdr/.img (same voxel values as LittleEndian). |
| `Testing/Data/Input/BigEndian.img` | smoke | 1.2 KB | Image file (raw float32 BE voxels) of the BigEndian pair. |
| `Testing/Data/Input/LittleEndianZ.hdr` | smoke | 348 B | Header of a mixed pair: uncompressed .hdr with a gzip-compressed .img.gz (LittleEndianZ.img.gz). ITK reads it; nibabel 5.3 looks only for LittleEndianZ.img and cannot load the data. |
| `Testing/Data/Input/LittleEndianZ.img.gz` | smoke | 89 B | Gzip-compressed image of the LittleEndianZ pair (decompresses to the bytes of LittleEndian.img). |
| `Testing/Data/Input/LittleEndianCompressed.hdr` | smoke | 348 B | Header (identical bytes to LittleEndian.hdr) of the LittleEndianCompressed .hdr + .img.gz pair used by ITK's itkNiftiIOLittleEndianCompressed test. |
| `Testing/Data/Input/LittleEndianCompressed.img.gz` | smoke | 71 B | Gzip-compressed image of the LittleEndianCompressed pair (a different gzip stream of the same payload). |
| `Testing/Data/Input/BigEndianCompressed.hdr` | smoke | 348 B | Big-endian Analyze header (same bytes as BigEndian.hdr) whose image exists both uncompressed (.img) and compressed (.img.gz); ITK's tests open the pair through each of the three names. |
| `Testing/Data/Input/BigEndianCompressed.img` | smoke | 1.2 KB | Uncompressed image of the BigEndianCompressed pair (same bytes as BigEndian.img). |
| `Testing/Data/Input/BigEndianCompressed.img.gz` | smoke | 69 B | Gzip-compressed image of the BigEndianCompressed pair: big-endian + compressed + two-file layout in one case. |
| `Testing/Data/Input/LPSLabels.nii.gz` | smoke | 64.9 KB | Real 256x256x124 scan (0.94x0.94x1.5 mm, ~0.40 rad oblique, LAS) holding a small label image stored as int16 with scl_slope 1698: qform=1 and sform=1 agree. Base case of ITK's direction read/write test. |
| `Testing/Data/Input/LPSLabels_noqform.nii.gz` | smoke | 64.9 KB | Same image with qform_code 0 and sform_code 1: the sform-only path. |
| `Testing/Data/Input/LPSLabels_nosform.nii.gz` | smoke | 64.9 KB | Same image with qform_code 1 and sform_code 0: the qform-only path. |
| `Testing/Data/Input/NonOrthoSform.nii.gz` | smoke | 81.8 KB | Same image with qform_code 0 and a NON-orthogonal sform (shear; obliquity 0.44 vs 0.40): readers that build an orthonormal direction matrix must decide how to handle shear (ITK warns/rejects). |
| `Testing/Data/Input/itkNiftisform2DirectionDef.nii.gz` | smoke | 11.0 KB | Clinical-like 432x512x25 int16 (0.27x0.27x4.55 mm, slightly oblique) with qform_code 1 and sform_code 2 that differ in the 4th decimal: tests which of qform/sform defines the direction (data zeroed). |
| `Modules/IO/NIFTI/test/Input/SlopeInterceptUCHAR.nii.gz` | smoke | 309 B | uint8 16x5x16 with scl_slope 2 and scl_inter 1.23456, qform_code 1 / sform_code 0, LPS storage order: scaled 8-bit data plus a non-LAS/RAS orientation. |
| `Modules/IO/NIFTI/test/Input/xyzt_units_test_scl.nii.gz` | smoke | 134 B | 8x8x4x5 float64 with xyzt_units 19 (micrometres + milliseconds): pixdim 400/1200 must be converted to 0.4 mm and 1.2 s. |
| `Modules/IO/NIFTI/test/Input/xyzt_units_test_scl_mm_s.nii.gz` | smoke | 135 B | The same image declared in mm and seconds (xyzt_units 10, pixdim 0.4/1.2): the reference for the units test. |
| `Modules/IO/NIFTI/test/Input/SmallVoxels.nii.gz` | smoke | 1.0 KB | 100x120x9 float64 with microscopic voxels (0.001x0.001x0.0302 mm), oblique (~0.35 rad), qform=sform=1, raw scl_slope 0 (= no scaling): precision limits of affine handling. |
| `Modules/IO/NIFTI/test/Input/SmallVoxels_noqform.nii.gz` | smoke | 1.0 KB | SmallVoxels with qform_code 0 (sform only). |
| `Modules/IO/NIFTI/test/Input/SmallVoxels_nosform.nii.gz` | smoke | 987 B | SmallVoxels with sform_code 0 (qform only). |
| `Modules/IO/NIFTI/test/Input/SmallVoxelsNonOrthoSform.nii.gz` | smoke | 1.0 KB | SmallVoxels with a slightly non-orthogonal sform and qform_code 0. |
| `Modules/IO/NIFTI/test/Input/SmallVoxels_AffinePrecision.nii.gz` | smoke | 129 B | 5x7x6 float64 at 0.3 mm converted by mnc2nii, sform only (qform_code 0, but quatern fields filled): ITK's affine-precision test. |
| `Modules/IO/NIFTI/test/Input/ChickenEgg-zeros.nii.gz` | smoke | 7.5 KB | Real 128x128x95 acquisition of a chicken egg (0.87x0.87x0.80 mm, data zeroed) with qform_code 0 / sform_code 2 whose quatern fields encode a different spacing than the sform: ITK's 'qform/sform different spacing' test. |
| `Testing/Data/Input/r16slice.nii.gz` | smoke | 66.7 KB | 2D 256x256 float32 brain slice (1 mm, qform 2 / sform 1): fixed image of the classic ITK/ANTs 2D registration pair. |
| `Testing/Data/Input/r64slice.nii.gz` | smoke | 65.6 KB | 2D 256x256 float32 brain slice: moving image of the r16/r64 registration pair (rotated/shifted relative to r16). |
