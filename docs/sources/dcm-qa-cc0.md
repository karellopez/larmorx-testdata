# dcm-qa-cc0

Single DICOM files from the validation sets the authors of dcm2niix publish for checking it: github.com/neurolabusc, the repositories `dcm_qa*` whose `LICENSE` file is CC0-1.0 (GitHub's own reading of each file, checked 2026-12-23).

| | |
|---|---|
| Origin | `https://github.com/neurolabusc/<repository>`, each at the commit in the file's URL |
| Licence | **CC0-1.0**, each repository's `LICENSE` |
| Selection | of each repository at most four images, of different series, the smallest first, 5 MB at most (`tools/dcm-qa/make_catalog.py`) |
| Retrieved | 2026-12-23 |
| Catalog | [`catalog/dcm-qa-cc0.toml`](../../catalog/dcm-qa-cc0.toml) |

larmorx's own checks use the repositories whole (54,627 files): its `validation/investigations/dcm2niix/fetch_dcm_qa.py` downloads them at the same commits. Four repositories without a licence (`dcm_validate`, `dcm_qa_elekta`, `dcm_qa_idc`, `dcm_qa_varian`) are not used.

## Files

| File | Bytes | What it is |
|---|---:|---|
| `dcm_qa_jpg/In/cid0/image.dcm` | 2,222 | an unnamed maker, 32x32x1x1, 16 bits, lossless JPEG |
| `dcm_qa_jpg/In/gdcm_lossless_rgb/0001_1.3.12.2.1107.5.2.43.67093.2022071112123439621008676.dcm` | 794,174 | Siemens, 72x72x39x1, 8 bits, lossless JPEG |
| `dcm_qa_physio/In/6_func-bold_task-rest_acq-dualecho_run-1_dicom/0348_1.3.12.2.1107.5.2.50.177514.2026060313552117891939577.dcm` | 754,768 | Siemens, 80x80x58x1, 16 bits, lossless JPEG |
| `dcm_qa_physio/In/5_func-bold_task-rest_acq-dualecho_run-1_dicom/0232_1.3.12.2.1107.5.2.50.177514.2026060313551350262238965.dcm` | 769,776 | Siemens, 80x80x58x1, 16 bits, lossless JPEG |
| `dcm_qa_physio/In/9_cmrr_physio_uuid/imaging-echo2.dcm` | 1,027,584 | Siemens, 82x82x56x1, 16 bits |
| `dcm_qa_physio/In/1_anat-scout_ses-1_acq-sophielab/0128_1.3.12.2.1107.5.2.50.177514.2026060313541367480937710.dcm` | 2,063,494 | Siemens, 160x160x128x1, 16 bits, lossless JPEG |
| `dcm_qa_noRF/In/epi_noise_tests/14_fMRI_65sl_20TRs_3noise/0065_1.3.12.2.1107.5.2.43.67056.2026072216164261754581627.dcm` | 1,320,898 | Siemens, 90x90x65x1, 16 bits |
| `dcm_qa_noRF/In/epi_noise_tests/24_fMRI_65sl_20TRs_0noise/0065_1.3.12.2.1107.5.2.43.67056.2026072216175109073792658.dcm` | 1,320,934 | Siemens, 90x90x65x1, 16 bits |
| `dcm_qa_noRF/In/epi_noise_tests/19_fMRI_65sl_20TRs_7noise/0065_1.3.12.2.1107.5.2.43.67056.2026072216171638776987210.dcm` | 1,320,966 | Siemens, 90x90x65x1, 16 bits |
