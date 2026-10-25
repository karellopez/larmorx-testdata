# openneuro-ds002603

The data panel's **Philips multiband**: one subject (sub-01) scanned with the same working-memory task single-band (TR 2 s) and multiband 4 (TR 0.55 s, 588 volumes), each run with its own reversed-phase-encoding EPI, and a phase-difference map that names both runs. See [`../panel.md`](../panel.md).

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002603/versions/1.0.0>: "MB-EPI-comparison" |
| Version | snapshot `1.0.0`, dataset git commit `4e3c33fc9bc42b7138b97ea29f2ea0aae0913ea0` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file also matches the snapshot's own content key (git-annex `MD5E` key or git blob id) |
| Retrieved | 2026-10-24 |
| Licence | **CC0-1.0** |
| DOI | 10.18112/openneuro.ds002603.v1.0.0 |
| Catalog | [`catalog/openneuro-ds002603.toml`](../../catalog/openneuro-ds002603.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (in the collection): `"License": "CC0"`; `HowToAcknowledge`: "Please cite this dataset using the corresponding DOI".

## Citation
Snoek L, Beemsterboer T, Scholte HS. MB-EPI-comparison. OpenNeuro ds002603 v1.0.0, doi:10.18112/openneuro.ds002603.v1.0.0.

## Selection
The proposal's optional thirteenth dataset, approved with the panel (2026-10-24): the only Philips multiband in the panel, beside ds005040's single-band Philips. Of the session's four task runs, the single-band 3 mm run and the multiband-4 3 mm run are taken, with their reversed-phase-encoding EPIs; the 2 mm and 2.7 mm multiband runs are left out.

## Checked after the fetch
- **Scanner:** Philips, 3 T, in every sidecar (no model name); every image is **float32** (stored after the vendor's scaling).
- **Single-band BOLD** (`acq-SeqMm3Tr2000`): 80 × 80 × 36 × 160, 3 × 3 × 3.3 mm, TR 2 s, 36 ascending slices within 1.94 s, SENSE 2, `PhaseEncodingDirection` j, `TotalReadoutTime` 0.0269 s.
- **Multiband-4 BOLD** (`acq-Mb4Mm3Tr550`): 80 × 80 × 36 × **588**, TR 0.55 s, `MultibandAccelerationFactor` 4 (36 slices, 9 distinct times), in-plane factor 1.51, `TotalReadoutTime` 0.0323 s.
- **Reversed-phase-encoding EPIs:** 80 × 80 × 36 × 3 each, j-, each `IntendedFor` its run.
- **Phase difference** (`acq-Mm2`): 128³ at 2 mm, `EchoTime1` 3 ms, `EchoTime2` 8 ms, one magnitude; its `IntendedFor` names **four** runs, the two in the panel and two that are not (`acq-Mb4Mm2Tr1600`, `acq-Mb4Mm27Tr700`), so two field maps claim each panel run.
- **Anatomy:** T1w 256 × 256 × 250 at 1 mm (sagittal), T2w 240 × 240 × 70 at 1 × 1 × 2 mm.
- Every image read to its end: complete.

## Defacing
The dataset states nothing about defacing. Checked on the fetched files:

| File | Result | The site may show |
|---|---|---|
| `sub-01/anat/sub-01_acq-SaggitalNsig1Mm1_T1w.nii.gz` | defaced: the face's voxels set to 0 below the brow; no nose, mouth or eyes | the head |
| `sub-01/anat/sub-01_acq-Nsig1Mm1_T2w.nii.gz` | defaced: the face's voxels set to 0 below the brow | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 8 | 10.7 KB |
| full | 8 | 246.8 MB |
| **total** | **16** | **246.8 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002603/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002603.toml`](../../catalog/openneuro-ds002603.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 429 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `sub-01/func/sub-01_task-wm_acq-SeqMm3Tr2000_bold.nii.gz` | full | 51.2 MB | Philips single-band BOLD, 3 mm, TR 2 s. |
| `sub-01/func/sub-01_task-wm_acq-SeqMm3Tr2000_bold.json` | smoke | 2.2 KB | BIDS sidecar. |
| `sub-01/func/sub-01_task-wm_acq-Mb4Mm3Tr550_bold.nii.gz` | full | 176.5 MB | Philips multiband-4 BOLD, 3 mm, TR 0.55 s (the panel's shortest TR), ascending within band. |
| `sub-01/func/sub-01_task-wm_acq-Mb4Mm3Tr550_bold.json` | smoke | 2.3 KB | BIDS sidecar. |
| `sub-01/fmap/sub-01_acq-SeqMm3Tr2000_dir-wm_epi.nii.gz` | full | 967.7 KB | Reversed-PE EPI for the single-band run (IntendedFor). |
| `sub-01/fmap/sub-01_acq-SeqMm3Tr2000_dir-wm_epi.json` | smoke | 1.3 KB | BIDS sidecar. |
| `sub-01/fmap/sub-01_acq-Mb4Mm3Tr550_dir-wm_epi.nii.gz` | full | 928.6 KB | Reversed-PE EPI for the multiband run (IntendedFor). |
| `sub-01/fmap/sub-01_acq-Mb4Mm3Tr550_dir-wm_epi.json` | smoke | 1.3 KB | BIDS sidecar. |
| `sub-01/fmap/sub-01_acq-Mm2_phasediff.nii.gz` | full | 1.9 MB | Philips phase difference (EchoTime1 3 ms, EchoTime2 8 ms, magnitude1 only), IntendedFor all four runs: two field maps claim the same runs. |
| `sub-01/fmap/sub-01_acq-Mm2_phasediff.json` | smoke | 1.3 KB | BIDS sidecar. |
| `sub-01/fmap/sub-01_acq-Mm2_magnitude1.nii.gz` | full | 2.3 MB | Philips field-map magnitude (single echo, no sidecar). |
| `sub-01/anat/sub-01_acq-SaggitalNsig1Mm1_T1w.nii.gz` | full | 9.0 MB | Philips 3D T1w, sagittal, 1 mm. |
| `sub-01/anat/sub-01_acq-SaggitalNsig1Mm1_T1w.json` | smoke | 952 B | BIDS sidecar. |
| `sub-01/anat/sub-01_acq-Nsig1Mm1_T2w.nii.gz` | full | 4.1 MB | Philips T2w, 240 x 240 x 70 at 1 x 1 x 2 mm (float32). |
| `sub-01/anat/sub-01_acq-Nsig1Mm1_T2w.json` | smoke | 902 B | BIDS sidecar. |
