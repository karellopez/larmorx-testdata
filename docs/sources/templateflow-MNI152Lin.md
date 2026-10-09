# templateflow-MNI152Lin

The Linear ICBM152 average at 2 mm, on the classic 91×109×91 grid, distributed by TemplateFlow. It **replaces the requested `tpl-MNI152NLin6Asym` res-02 T1w**, which this repository does not include.

## Why MNI152NLin6Asym is excluded
MNI152NLin6Asym is FSL's MNI152 template (`MNI152_T1_2mm` in FSL's `data/standard`). The evidence:
- **Name and authorship.** Its `template_description.json` names it "FSL's MNI ICBM 152 non-linear 6th Generation Asymmetric Average Brain Stereotaxic Registration Model". The only author listed is Janke AL.
- **Identifiers.** Its RRID is SCR_002823, which is FSL's RRID.
- **Header and grid.** Its header `descrip` is "FSL5.0", and it uses FSL's 2 mm grid.

Its licence situation:
- **No licence file.** `template_description.json` says "See LICENSE file", but the repository has no LICENSE file at any commit, and the S3 copy returns 404.
- **Upstream licence.** The upstream file is distributed only under the FSL licence, which is non-commercial and forbids reproduction without permission.

The project's rules forbid FSL-licensed data, and a template whose licence cannot be established cannot be redistributed in any case.

## Why MNI152Lin is the substitute
- **Same 2 mm matrix.** It has the same 91×109×91 matrix at 2 mm. Its origin is offset by half a voxel (−90.5, −126.5, −72.5 versus FSL's −90, −126, −72).
- **Same header style.** int16 data with qform = sform = 4.
- **Same permissive licence** as MNI152NLin2009cAsym.

It is useful wherever a test needs "the 91×109×91 2 mm MNI grid", for example the grid of fMRIPrep's AROMA and CIFTI outputs.

| | |
|---|---|
| Origin | TemplateFlow, <https://github.com/templateflow/tpl-MNI152Lin>; data served from `https://templateflow.s3.amazonaws.com/tpl-MNI152Lin/` |
| Version | template repository commit `c6b85bb304a3709fc5bfb570073bc1ec5eabe06a` |
| URLs | Images: versionId-pinned S3 URL, then the plain S3 URL. `template_description.json`: GitHub raw at the commit, then S3. `LICENSE`: GitHub raw at the commit only, because the S3 copy is an older text. |
| Integrity | SHA-256 in the catalog. Each S3 MD5 equals its git-annex key MD5 at the commit. |
| Retrieved | 2026-10-09 |
| Licence | **MNI-ICBM152**: the MNI permissive notice. See [templateflow-MNI152NLin2009cAsym](templateflow-MNI152NLin2009cAsym.md) for the text. |
| Catalog | [`catalog/templateflow-MNI152Lin.toml`](../../catalog/templateflow-MNI152Lin.toml) |

## Licence evidence
- **`template_description.json`** says "See LICENSE file".
- **`LICENSE` at the commit** (included in the collection) has two sections:
  - **"Base License".** This is the McConnell Brain Imaging Centre notice (Copyright (C) 1993–2009 Louis Collins, MNI, McGill University; permission to use, copy, modify and distribute for any purpose without fee, provided the copyright notice appears in all copies).
  - **A GPL-2 section** for files with the `desc-SPM12` entity. None of those files are used here.

## Citation
- Mazziotta JC, Toga AW, Evans A, Fox P, Lancaster J (1995). A probabilistic atlas of the human brain: theory and rationale for its development. *NeuroImage* 2(2):89–101. doi:10.1006/nimg.1995.1012
- Mazziotta J, et al. (2001). A probabilistic atlas and reference system for the human brain: International Consortium for Brain Mapping (ICBM). *Phil Trans R Soc Lond B* 356:1293–1322. doi:10.1098/rstb.2001.0915
- Template: "Linear ICBM Average Brain (ICBM152) Stereotaxic Registration Model", <http://nist.mni.mcgill.ca/?p=798>
- Ciric R, et al. (2022). TemplateFlow. *Nat Methods* 19:1568–1571. doi:10.1038/s41592-022-01681-2


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 2.6 KB |
| standard | 2 | 1.5 MB |
| **total** | **4** | **1.5 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`templateflow/tpl-MNI152Lin/`). SHA-256, URLs and tags are in [`catalog/templateflow-MNI152Lin.toml`](../../catalog/templateflow-MNI152Lin.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `template_description.json` | smoke | 1.4 KB | TemplateFlow metadata (licence pointer 'See LICENSE file'). |
| `LICENSE` | smoke | 1.2 KB | Licence text at the pinned commit: MNI permissive notice for the base files (the desc-SPM12 files it also mentions, GPL-2, are not used here). Fetched from GitHub because the S3 copy is an older text. |
| `tpl-MNI152Lin_res-02_T1w.nii.gz` | standard | 1.4 MB | Linear ICBM152 T1w at 2 mm on the classic 91x109x91 grid (int16, qform=sform=4). Substitute for the requested MNI152NLin6Asym res-02 T1w (FSL-licensed, excluded): same matrix and voxel size, origin offset by half a voxel. |
| `tpl-MNI152Lin_res-02_desc-brain_mask.nii.gz` | standard | 25.6 KB | 2 mm brain mask on the 91x109x91 grid (uint8). |
