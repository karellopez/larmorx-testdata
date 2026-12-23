# dcm-qa-bsd2

Single DICOM files from the validation sets the authors of dcm2niix publish for checking it: github.com/neurolabusc, the repositories `dcm_qa*` whose `LICENSE` file is BSD-2-Clause (GitHub's own reading of each file, checked 2026-12-23).

| | |
|---|---|
| Origin | `https://github.com/neurolabusc/<repository>`, each at the commit in the file's URL |
| Licence | **BSD-2-Clause**, each repository's `LICENSE` |
| Selection | of each repository at most four images, of different series, the smallest first, 5 MB at most (`tools/dcm-qa/make_catalog.py`) |
| Retrieved | 2026-12-23 |
| Catalog | [`catalog/dcm-qa-bsd2.toml`](../../catalog/dcm-qa-bsd2.toml) |

larmorx's own checks use the repositories whole (54,627 files): its `validation/investigations/dcm2niix/fetch_dcm_qa.py` downloads them at the same commits. Four repositories without a licence (`dcm_validate`, `dcm_qa_elekta`, `dcm_qa_idc`, `dcm_qa_varian`) are not used.

## Files

| File | Bytes | What it is |
|---|---:|---|
| `dcm_qa/In/Synthetic/csa_vector_truncated/0.dcm` | 1,398 | Siemens, 4x4x1x1, 16 bits |
| `dcm_qa/In/Synthetic/csa_vector_complete/0.dcm` | 1,440 | Siemens, 4x4x1x1, 16 bits |
| `dcm_qa/In/Orientation/axmb/AxAsc36mb2a/jpg1.dcm` | 347,380 | Siemens, 516x516x1x1, 16 bits, lossless JPEG |
| `dcm_qa/In/Orientation/sag/sagasc35/MR.1.3.12.2.1107.5.2.32.35131.2014031013000537156690252` | 382,888 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_nih/In/20180918GE/mr_0005/axial_epi_fmri_sequential_i_to_s-00005.dcm` | 25,092 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_nih/In/20180918GE/mr_0007/axial_epi_fmri_sequential_s_to_i-00002.dcm` | 25,094 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_nih/In/20180918GE/mr_0004/axial_epi_fmri_interleaved_i_to_s-00005.dcm` | 25,098 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_nih/In/20180918GE/mr_0006/axial_epi_fmri_interleaved_s_to_i-00002.dcm` | 25,106 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_uih/In/DTI_134434/dti_tra_dir16_PA_rot_SaveBySlc__140451/00000001.dcm` | 188,756 | United Imaging, 320x256x1x1, 16 bits |
| `dcm_qa_uih/In/DTI_134434/dti_tra_dir16_PA_SaveBySlc__135612/00000001.dcm` | 188,794 | United Imaging, 320x256x1x1, 16 bits |
| `dcm_qa_uih/In/DTI_134434/dti_tra_dir16_AP_SaveBySlc__140028/00000001.dcm` | 188,828 | United Imaging, 320x256x1x1, 16 bits |
| `dcm_qa_uih/In/DTI_132225/dti_tra_dir16_PA_rot_SaveBySlc__134057/00000001.dcm` | 188,838 | United Imaging, 320x256x1x1, 16 bits |
| `dcm_qa_enh/In/Siemens/XA10/6_2.dcm` | 147,100 | Siemens, 64x64x6x1, 16 bits |
| `dcm_qa_enh/In/Philips/IM_0027_fMAP.dcm` | 670,102 | Philips, 64x64x32x2, 16 bits |
| `dcm_qa_ge/In/SliceTimingMPh/2_fMRI_Multiphase_Des/0001.dcm` | 25,808 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_ge/In/SliceTimingMPh/3_fMRI_Multiphase_Des_0.35Delay/0001.dcm` | 25,824 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_ge/In/SliceTimingMPh/5_fMRI_Multiphase_Des_VariableDelays1s/0009.dcm` | 25,904 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_ge/In/SliceTiming/2_Ax_fMRI_HB8_72sl_int_asc/0015.dcm` | 27,718 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_philips/In/Magdeburg_2014/fmri/201_EPI_asc_CLEAR_0001_01.dcm` | 16,226 | Philips, 64x64x1x1, 16 bits |
| `dcm_qa_philips/In/Vanderbilt_2018/601_WIP_dti_ax/1248.dcm` | 22,030 | Philips, 80x80x1x1, 16 bits |
| `dcm_qa_philips/In/Bangalore_2008/dwi_no-phi/IM_0001` | 41,372 | Philips, 128x128x1x1, 16 bits |
| `dcm_qa_philips_asl/In/Classic/401_3D_pCASL_6mm/0001.dcm` | 21,910 | Philips, 80x80x1x1, 16 bits |
| `dcm_qa_philips_asl/In/Classic/402_SOURCE_-_3D_pCASL_6mm/0015.dcm` | 21,970 | Philips, 80x80x1x1, 16 bits |
| `dcm_qa_philips_asl/In/Classic/301_ASL_MultiPhase/0001.dcm` | 22,366 | Philips, 80x80x1x1, 16 bits |
| `dcm_qa_philips_asl/In/Classic/302_SOURCE_-_ASL_MultiPhase/0049.dcm` | 22,392 | Philips, 80x80x1x1, 16 bits |
| `dcm_qa_xa30/In/25_asl_2d_tra/0002_1.3.12.2.1107.5.2.43.67093.2022071112142243550512646.dcm` | 272,758 | Siemens, 64x64x12x1, 16 bits |
| `dcm_qa_xa30/In/28_asl_2d_tra/0001_1.3.12.2.1107.5.2.43.67093.2022071112144709702713453.dcm` | 298,516 | Siemens, 64x64x12x1, 16 bits |
| `dcm_qa_xa30/In/27_asl_2d_tra/0001_1.3.12.2.1107.5.2.43.67093.2022071112144703157113445.dcm` | 298,552 | Siemens, 64x64x12x1, 16 bits |
| `dcm_qa_xa30/In/9_gre_field_mapping/0001_1.3.12.2.1107.5.2.43.67093.2022071112105958125005113.dcm` | 461,612 | Siemens, 64x64x33x1, 16 bits |
| `dcm_qa_xa60/In/XA60/DICOM/24100413/39280000/75739673` | 212,484 | Siemens, 64x64x10x1, 16 bits |
| `dcm_qa_xa60/In/XA60/DICOM/24100413/39280000/75739750` | 212,836 | Siemens, 64x64x10x1, 16 bits |
| `dcm_qa_xa60/In/XA60/DICOM/24100413/39280000/75739475` | 213,056 | Siemens, 64x64x10x1, 16 bits |
| `dcm_qa_xa60/In/XA60/DICOM/24100413/39280000/75739508` | 213,132 | Siemens, 64x64x10x1, 16 bits |
| `dcm_qa_asl/In/T1/0004.dcm` | 239,402 | Siemens, 256x256x1x1, 16 bits |
| `dcm_qa_asl/In/pCASL3Dve/20_jw_tgse_PCASL_singleShot_6PLDs_8Averages/0381.dcm` | 319,566 | Siemens, 320x320x1x1, 16 bits |
| `dcm_qa_asl/In/pCASL2Dve/11_to_ep2d_PCASL/0002.dcm` | 334,358 | Siemens, 320x320x1x1, 16 bits |
| `dcm_qa_asl/In/pCASL2D/10_pcasl_2d_m0/0001.dcm` | 383,222 | Siemens, 360x360x1x1, 16 bits |
| `dcm_qa_ct/In/Synthetic/tilt_classic_nospacing_0/0.dcm` | 1,004 | Siemens, 4x4x1x1, 16 bits |
| `dcm_qa_ct/In/Synthetic/unequal_classic_descending_0/3.dcm` | 1,010 | Siemens, 4x4x1x1, 16 bits |
| `dcm_qa_ct/In/Synthetic/tilt_classic_ffs_20/0.dcm` | 1,022 | Siemens, 4x4x1x1, 16 bits |
| `dcm_qa_ct/In/Synthetic/tilt_classic_rows_20/0.dcm` | 1,024 | Siemens, 4x4x1x1, 16 bits |
| `dcm_qa_decubitus/In/HFP/2_t1_fl2d_sag/0018_1.3.12.2.1107.5.2.43.67060.2022040715195864706665877.dcm` | 265,080 | Siemens, 256x256x1x1, 16 bits |
| `dcm_qa_decubitus/In/HFS/3_t1_fl2d_sag/0018_1.3.12.2.1107.5.2.43.67060.2022040715053476137160836.dcm` | 265,088 | Siemens, 256x256x1x1, 16 bits |
| `dcm_qa_decubitus/In/HFDR/2_t1_fl2d_sag/0003_1.3.12.2.1107.5.2.43.67060.2022040715140257499663177.dcm` | 265,134 | Siemens, 256x256x1x1, 16 bits |
| `dcm_qa_decubitus/In/HFDL/2_t1_fl2d_sag/0028_1.3.12.2.1107.5.2.43.67060.202204071525442153668558.dcm` | 265,146 | Siemens, 256x256x1x1, 16 bits |
| `dcm_qa_deident/In/00004.dcm` | 139,964 | GE, 256x256x1x1, 16 bits |
| `dcm_qa_mosaic/In/ep2d_Int_4/IM-0003-0002.dcm` | 429,054 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_mosaic/In/ep2d_Asc_2/IM-0001-0001.dcm` | 431,666 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_mosaic/In/ep2d_Asc_HF_10/IM-0009-0002.dcm` | 431,852 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_mosaic/In/ep2d_Int_HF_5/IM-0004-0001.dcm` | 431,852 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_stc/In/GE/RTIAold/15_Zugfahrt/0054.dcm` | 20,778 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_stc/In/GE/TriggerTime/4_epi_ascending/0001_t187.dcm` | 22,496 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_stc/In/GE/RTIA/2_epiRT_ascending/0014.dcm` | 24,270 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_stc/In/GE/ProtocolDataBlock/mr_0005/axial_epi_fmri_sequential_i_to_s-00005.dcm` | 25,092 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_trt/In/09_EPI_mph_acc1_nointerp/i83098.MRDC.1` | 30,792 | GE, 80x80x1x1, 16 bits |
| `dcm_qa_trt/In/11_EPI_mph_acc1_interpPF/i84175.MRDC.1` | 30,792 | GE, 80x80x1x1, 16 bits |
| `dcm_qa_trt/In/03_EPI_mph_hb6_acc1_nointerp/i80005.MRDC.1` | 30,854 | GE, 80x80x1x1, 16 bits |
| `dcm_qa_trt/In/05_EPI_mph_hb3_acc2_nointerp/i80928.MRDC.1` | 30,876 | GE, 80x80x1x1, 16 bits |
| `dcm_qa_fmap/In/GE/2_3db0maps/i100221.MRDC.43` | 50,050 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_fmap/In/GE/6_CV_Neuro/i100593.MRDC.14` | 50,228 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_fmap/In/GE/3_3db0maps/i100389.MRDC.44` | 50,298 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_fmap/In/Siemens/2_gre_field_magph/e1_36.dcm` | 104,222 | Siemens, 64x64x1x1, 16 bits |
| `dcm_qa_canon/In/9000_DTI_PA-ortho/0021.dcm` | 15,582 | Canon, 80x80x1x1, 16 bits |
| `dcm_qa_canon/In/10000_DTI_AP-ortho/0021.dcm` | 15,584 | Canon, 80x80x1x1, 16 bits |
| `dcm_qa_canon/In/11000_DTI_PA-SAG_20d/0001.dcm` | 15,590 | Canon, 80x80x1x1, 16 bits |
| `dcm_qa_canon/In/13000_DTI_PA-COR_20d/0007.dcm` | 15,590 | Canon, 80x80x1x1, 16 bits |
| `dcm_qa_toshiba/In/Galan/7006_DTI_ortho/0021.dcm` | 86,412 | Toshiba, 64x64x1x1, 16 bits |
| `dcm_qa_toshiba/In/Galan/8006_DTI_AX_30d/0009.dcm` | 86,458 | Toshiba, 64x64x1x1, 16 bits |
| `dcm_qa_toshiba/In/Galan/9006_DTI_COR_20d/0021.dcm` | 86,472 | Toshiba, 64x64x1x1, 16 bits |
| `dcm_qa_toshiba/In/Galan/6006_DTI_SAG_30d/0007.dcm` | 86,520 | Toshiba, 64x64x1x1, 16 bits |
| `dcm_qa_pdt2/In/Siemens/VE11/0001.dcm` | 150,016 | Siemens, 64x64x1x1, 16 bits |
| `dcm_qa_agfa/Agfa/011-0003.img` | 349,406 | Siemens, 64x64x25x1, 16 bits |
| `dcm_qa_agfa/Siemens/011-0001.img` | 349,568 | Siemens, 64x64x25x1, 16 bits |
| `dcm_qa_polar/In/7_FM_cv12_1_3mm/032.dcm` | 50,650 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_polar/In/8_FM_cv12_3_3mm/091.dcm` | 50,654 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_polar/In/9_FM_cv12_0_3mm/091.dcm` | 50,654 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_polar/In/6_FM_cv12_2_3mm/032.dcm` | 50,656 | GE, 128x128x1x1, 16 bits |
| `dcm_qa_sag/In/2_gre_field_mapping/2.dcm` | 104,802 | Siemens, 42x64x1x1, 16 bits |
| `dcm_qa_sag/In/6_DWI_SagAP/0027_1.3.12.2.1107.5.2.43.67060.2024100913483797228417237.dcm` | 145,418 | Siemens, 82x82x1x1, 16 bits |
| `dcm_qa_sag/In/7_DWI_SagHF/0027_1.3.12.2.1107.5.2.43.67060.202410091350243636322301.dcm` | 148,134 | Siemens, 82x82x1x1, 16 bits |
| `dcm_qa_sag/In/XA30/classic/5001_Product_EPI_Sag_Ascending/5001032.dcm` | 180,340 | Siemens, 86x86x1x1, 16 bits |
| `dcm_qa_me/In/2_me_FieldMap_GRE/0020.dcm` | 133,848 | Siemens, 64x64x1x1, 16 bits |
| `dcm_qa_me/In/3_me_FieldMap_GRE/0034_e2_ph.dcm` | 133,890 | Siemens, 64x64x1x1, 16 bits |
| `dcm_qa_me/In/4_me_fMRI/0002_e2.dcm` | 426,176 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_seg/In/implicit.dcm` | 1,348 | an unnamed maker, 3x3x3x1, 1 bits |
| `dcm_qa_seg/In/shared.dcm` | 1,354 | an unnamed maker, 3x3x3x1, 1 bits |
| `dcm_qa_seg/In/related_only.dcm` | 1,358 | an unnamed maker, 3x3x1x1, 1 bits |
| `dcm_qa_seg/In/refs_i.dcm` | 1,390 | an unnamed maker, 3x3x1x1, 1 bits |
| `dcm_qa_rgb/In/jpeg_baseline_ybr422/jpeg_baseline_ybr422.dcm` | 2,416 | an unnamed maker, 64x48x1x1, 8 bits, lossy JPEG |
| `dcm_qa_rgb/In/jpeg_lossless_sv1/jpeg_lossless_sv1.dcm` | 4,288 | an unnamed maker, 64x48x1x1, 8 bits, lossless JPEG |
| `dcm_qa_rgb/In/rle/rle.dcm` | 4,964 | an unnamed maker, 64x48x1x1, 8 bits, run lengths |
| `dcm_qa_rgb/In/palette/palette.dcm` | 5,686 | an unnamed maker, 64x48x1x1, 8 bits |
| `dcm_qa_dti/In/Prisma/MR.1.3.12.2.1107.5.2.43.67060.2018042313055670956302575` | 508,350 | Siemens, 432x432x1x1, 16 bits |
| `dcm_qa_dti/In/Prisma/MR.1.3.12.2.1107.5.2.43.67060.2018042313174720924816752` | 510,386 | Siemens, 432x432x1x1, 16 bits |
| `dcm_qa_dti/In/Prisma/MR.1.3.12.2.1107.5.2.43.67060.2018042313134635787212011` | 510,774 | Siemens, 432x432x1x1, 16 bits |
| `dcm_qa_dti/In/Prisma/MR.1.3.12.2.1107.5.2.43.67060.2018042313095174226307293` | 512,766 | Siemens, 432x432x1x1, 16 bits |
| `dcm_qa_parametermap/In/pm_1ch.dcm` | 4,428 | Hitachi, 4x4x3x1, 32 bits |
| `dcm_qa_parametermap/In/pm_3ch_implicit.dcm` | 8,302 | an unnamed maker, 4x4x9x1, 32 bits |
| `dcm_qa_parametermap/In/pm_3ch.dcm` | 8,646 | Hitachi, 4x4x9x1, 32 bits |
| `dcm_qa_parametermap/In/pm_3ch_lutdim.dcm` | 8,722 | Hitachi, 4x4x9x1, 32 bits |
| `dcm_qa_ts/In/6.dcm` | 236,244 | Siemens, 384x384x1x1, 16 bits, lossless JPEG |
| `dcm_qa_table/In/GE/Exam1487_Laser711mm/06_Ax_fMRI_HF_I11.1_S15.9/i18247118.MRDC.7` | 25,828 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_table/In/GE/Exam1487_Laser711mm/08_Ax_fMRI_HF_I01.1_S25.9/i18247246.MRDC.24` | 25,834 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_table/In/GE/Exam1486_Laser794mm/02_Ax_fMRI_FF_I11.1_S15.9/i18246605.MRDC.6` | 25,836 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_table/In/GE/Exam1487_Laser711mm/03_Ax_fMRI_FF_I21.1_S05.9/i18246998.MRDC.10` | 25,836 | GE, 64x64x1x1, 16 bits |
| `dcm_qa_enh_compressed/In/jpeg/philips_asl.dcm` | 431,686 | Philips, 80x80x6x8, 16 bits, lossless JPEG |
| `dcm_qa_enh_compressed/In/jpeg/philips_fmap.dcm` | 1,546,964 | Philips, 80x80x53x4, 16 bits, lossless JPEG |
| `dcm_qa_enh_compressed/In/jpeg/canon_dti.dcm` | 2,082,190 | Canon, 80x80x40x13, 16 bits, lossless JPEG |
| `dcm_qa_12bit/In/12bitSigned_0x0F0F.dcm` | 356,478 | Siemens, 384x384x1x1, 16 bits |
| `dcm_qa_ep3d/In/9_func-bold_task-rest_acq-3d2shots_run-3/0484_1.3.12.2.1107.5.2.50.177514.2026070709504063614108455.dcm` | 365,004 | Siemens, 76x76x44x1, 16 bits, lossless JPEG |
| `dcm_qa_ep3d/In/7_func-bold_task-rest_acq-3d3echo_run-2/0132_1.3.12.2.1107.5.2.50.177514.2026070709495799491204186.dcm` | 366,064 | Siemens, 76x76x44x1, 16 bits, lossless JPEG |
| `dcm_qa_ep3d/In/5_func-bold_task-rest_acq-3d_run-1/0220_1.3.12.2.1107.5.2.50.177514.2026070709491990740002824.dcm` | 385,692 | Siemens, 76x76x44x1, 16 bits, lossless JPEG |
| `dcm_qa_ep3d/In/8_func-bold_task-rest_acq-3d3echo_run-2/0132_1.3.12.2.1107.5.2.50.177514.2026070709495799680704187.dcm` | 530,580 | Siemens, 76x76x44x1, 16 bits, lossless JPEG |
