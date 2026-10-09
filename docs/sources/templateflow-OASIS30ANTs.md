# templateflow-OASIS30ANTs

The OASIS-30 template built with ANTs for MICCAI 2016, as distributed by TemplateFlow. It is **fMRIPrep's default skull-stripping template**: the T1w, the brain probability prior and the brain+cerebellum extraction mask are exactly what `antsBrainExtraction` consumes in fMRIPrep and sMRIPrep.

| | |
|---|---|
| Origin | TemplateFlow, <https://github.com/templateflow/tpl-OASIS30ANTs>; data served from `https://templateflow.s3.amazonaws.com/tpl-OASIS30ANTs/` |
| Version | template repository commit `e37b3f4e0e50b6c2f79e9e01e8f1aeffcb69fc7f` (2022-03-31) |
| URLs | Images: versionId-pinned S3 URL, then the plain S3 URL. `template_description.json`: `raw.githubusercontent.com` at the commit, then S3. |
| Integrity | SHA-256 in the catalog. Each S3 MD5 equals its git-annex key MD5 at the commit. |
| Retrieved | 2026-10-09 |
| Licence | **CC-BY-4.0** |
| Catalog | [`catalog/templateflow-OASIS30ANTs.toml`](../../catalog/templateflow-OASIS30ANTs.toml) |

## Licence evidence
- **Template metadata.** `template_description.json` at the commit, which is included in the collection, says `"License": "CC BY 4.0"`.
- **Upstream record.** The upstream release, ANTs/ANTsR Brain Templates on figshare (<https://figshare.com/articles/ANTs_ANTsR_Brain_Templates/915436>, doi:10.6084/m9.figshare.915436.v2), is published under CC BY 4.0.
- **No LICENSE file.** The repository has no LICENSE file, and never had one.
- **Attribution is required.** Cite the works below.

## Citation
- Avants BB, Tustison NJ, Song G, Cook PA, Klein A, Gee JC (2011). A reproducible evaluation of ANTs similarity metric performance in brain image registration. *NeuroImage* 54(3):2033–2044. doi:10.1016/j.neuroimage.2010.09.025
- Marcus DS, et al. (2007). Open Access Series of Imaging Studies (OASIS). *J Cogn Neurosci* 19(9):1498–1507. doi:10.1162/jocn.2007.19.9.1498
- ANTs/ANTsR Brain Templates, figshare 915436.
- Ciric R, et al. (2022). TemplateFlow. *Nat Methods* 19:1568–1571. doi:10.1038/s41592-022-01681-2

## Selection
The files requested for this collection, all at res-01, which is the only resolution TemplateFlow publishes for OASIS30ANTs:
- `T1w`
- `desc-BrainCerebellumExtraction_mask`
- `label-brain_probseg`
- `desc-brain_mask`
- `template_description.json`

## Real-world properties worth knowing
- **Header codes.** qform = sform = 2 ("aligned"), unlike the MNI templates' 4.
- **Units.** xyzt_units = 2 (millimetres, no time unit).
- **Data type and matrix.** The T1w is float32 on a 216×291×256 matrix. That matrix is non-cubic, and its 291 is odd.


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 2 | 183.0 KB |
| standard | 3 | 35.2 MB |
| **total** | **5** | **35.4 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`templateflow/tpl-OASIS30ANTs/`). SHA-256, URLs and tags are in [`catalog/templateflow-OASIS30ANTs.toml`](../../catalog/templateflow-OASIS30ANTs.toml).

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `template_description.json` | smoke | 764 B | TemplateFlow metadata; its License field 'CC BY 4.0' is the licence evidence for this collection. |
| `tpl-OASIS30ANTs_res-01_T1w.nii.gz` | standard | 32.4 MB | OASIS-30 ANTs template T1w (216x291x256, 1 mm, float32, qform=sform=2 'aligned', xyzt_units mm only): fMRIPrep's default skull-stripping template, the moving image of antsBrainExtraction. |
| `tpl-OASIS30ANTs_res-01_desc-BrainCerebellumExtraction_mask.nii.gz` | standard | 264.9 KB | Brain+cerebellum extraction mask (uint8) used as the registration mask in fMRIPrep/ANTs brain extraction. |
| `tpl-OASIS30ANTs_res-01_label-brain_probseg.nii.gz` | standard | 2.6 MB | Brain probability prior (float32) warped to the subject during antsBrainExtraction. |
| `tpl-OASIS30ANTs_res-01_desc-brain_mask.nii.gz` | smoke | 182.2 KB | Binary brain mask (uint8) on the OASIS30ANTs grid; a mask with 'aligned' (code 2) q/sform. |
