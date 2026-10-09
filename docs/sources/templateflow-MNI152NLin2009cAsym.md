# templateflow-MNI152NLin2009cAsym

The ICBM 152 Nonlinear Asymmetrical template, version 2009c, as distributed by TemplateFlow. It is **fMRIPrep's default standard output space**, and fMRIPrep's normalisation and BOLD-to-template resampling target it.

| | |
|---|---|
| Origin | TemplateFlow, <https://github.com/templateflow/tpl-MNI152NLin2009cAsym> (a DataLad dataset); data served from `https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/` |
| Version | template repository commit `15d7c02160f79f5218d2545b4febebeecc11531d` (2026-01-06) |
| URLs | Images: S3 URL pinned with `?versionId=` first, then the plain S3 URL. Text files (`template_description.json`, `LICENSE`): `raw.githubusercontent.com` at the commit first, then the S3 version. |
| Integrity | SHA-256 in the catalog. Each S3 object's MD5 (its ETag) equals the MD5 in the git-annex key at the commit, so the commit describes exactly these bytes. |
| Retrieved | 2026-10-09 |
| Licence | **MNI-ICBM152**, a short name for the McConnell Brain Imaging Centre permissive notice quoted below. It is close to HPND, but no SPDX identifier matches it exactly. |
| Catalog | [`catalog/templateflow-MNI152NLin2009cAsym.toml`](../../catalog/templateflow-MNI152NLin2009cAsym.toml) |

## Licence evidence
`template_description.json` says `"License": "See LICENSE file"`. The repository's `LICENSE` at the commit (included in the collection) reads:

> Copyright (C) 1993–2004 Louis Collins, McConnell Brain Imaging Centre, Montreal Neurological Institute, McGill University. Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies. The authors and McGill University make no representations about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty. […]

The only condition is to keep the copyright notice with copies.

## Citation
- Fonov V, Evans AC, Botteron K, Almli CR, McKinstry RC, Collins DL (2011). Unbiased average age-appropriate atlases for pediatric studies. *NeuroImage* 54(1):313–327. doi:10.1016/j.neuroimage.2010.07.033
- Fonov VS, Evans AC, McKinstry RC, Almli CR, Collins DL (2009). Unbiased nonlinear average age-appropriate brain templates from birth to adulthood. *NeuroImage* 47:S102. doi:10.1016/S1053-8119(09)70884-5
- Ciric R, et al. (2022). TemplateFlow: FAIR-sharing of multi-scale, multi-species brain models. *Nat Methods* 19:1568–1571. doi:10.1038/s41592-022-01681-2

## Selection and substitutions
- **Included as requested:**
  - res-01 and res-02 `T1w`
  - res-01 and res-02 `desc-brain_mask`
  - res-01 `label-brain_probseg`
  - res-02 `desc-fMRIPrep_boldref`
  - `template_description.json`, plus the `LICENSE` as licence evidence
- **Substitution: res-02 `label-brain_probseg`.** TemplateFlow does not publish this file. It is absent from the git history and returns 404 on S3. The res-02 `label-GM`, `label-WM` and `label-CSF` probability maps take its place: they are on the same grid and under the same licence.
- **Tiers:**
  - `smoke`: res-02 T1w, both brain masks, the metadata
  - `standard`: everything else

## Real-world properties worth knowing
- **Different grid sizes.** res-01 is 193×229×193 and res-02 is 97×115×97. The res-02 grid is *not* a simple subsample of res-01.
- **Scaled res-02 brain mask.** It is uint8 storing 0/255 with scl_slope = 1/255. After scaling, its values are 0 and 1.00000006, not exactly 1.
- **Header codes.** The T1w, masks and probsegs have qform = sform = 4 (MNI_152). The fMRIPrep boldref has codes 1/1 on the same grid.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 5 | 2.0 MB |
| standard | 6 | 22.3 MB |
| **total** | **11** | **24.2 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`templateflow/tpl-MNI152NLin2009cAsym/`). SHA-256, URLs and tags are in [`catalog/templateflow-MNI152NLin2009cAsym.toml`](../../catalog/templateflow-MNI152NLin2009cAsym.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `template_description.json` | smoke | 1.6 KB | TemplateFlow metadata of the template (name, authors, references, RRID, licence pointer 'See LICENSE file'). |
| `LICENSE` | smoke | 682 B | The template's licence text (McConnell Brain Imaging Centre / MNI permissive notice); the licence evidence for this collection. |
| `tpl-MNI152NLin2009cAsym_res-02_T1w.nii.gz` | smoke | 1.8 MB | fMRIPrep's default standard space at 2 mm (97x115x97, int16, qform=sform=4 'MNI_152', RAS): the smoke-tier registration target and the most common 'res-2' output grid. |
| `tpl-MNI152NLin2009cAsym_res-02_desc-brain_mask.nii.gz` | smoke | 29.6 KB | 2 mm brain mask on the res-02 grid. Real-world quirk: stored as uint8 0/255 with scl_slope = 1/255, so a reader that ignores scaling sees 0/255 and a float32 scaling-aware reader gets 0 and 1.00000006 (not exactly 1); tests scl_slope handling and mask binarisation (> 0.5 versus == 1). |
| `tpl-MNI152NLin2009cAsym_res-02_desc-fMRIPrep_boldref.nii.gz` | standard | 1.8 MB | fMRIPrep's BOLD reference template at 2 mm (float32, qform=sform=1): target for BOLD-to-template registration tests; codes differ from the T1w (1 vs 4) on the same grid. |
| `tpl-MNI152NLin2009cAsym_res-02_label-GM_probseg.nii.gz` | standard | 1.0 MB | Grey-matter probability map at 2 mm (float32). Stands in for the requested res-02 label-brain_probseg, which TemplateFlow does not publish for this template. |
| `tpl-MNI152NLin2009cAsym_res-02_label-WM_probseg.nii.gz` | standard | 993.6 KB | White-matter probability map at 2 mm (float32); with GM/CSF gives a full 3-class prior set on one grid. |
| `tpl-MNI152NLin2009cAsym_res-02_label-CSF_probseg.nii.gz` | standard | 886.5 KB | CSF probability map at 2 mm (float32). |
| `tpl-MNI152NLin2009cAsym_res-01_T1w.nii.gz` | standard | 13.7 MB | The 1 mm MNI152NLin2009cAsym T1w (193x229x193, int16, qform=sform=4): full-resolution registration target used by fMRIPrep's anatomical normalisation. |
| `tpl-MNI152NLin2009cAsym_res-01_desc-brain_mask.nii.gz` | smoke | 159.5 KB | 1 mm brain mask (uint8, unscaled): mask on the res-01 grid; compare with the scaled res-02 mask. |
| `tpl-MNI152NLin2009cAsym_res-01_label-brain_probseg.nii.gz` | standard | 3.9 MB | 1 mm brain probability map (float32), the prior used for brain extraction and normalisation masking. |
