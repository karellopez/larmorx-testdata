# openneuro-ds005003

The data panel's **brain tumour**: patient RS001 (31, M), a 70 mL right frontal oligodendroglioma, on a Siemens Trio 3 T: an MPRAGE, a T2 BLADE of 5 mm slices 6 mm apart, and a rest and a motor-task run with complete slice-timing and phase-encoding metadata. See [`../panel.md`](../panel.md).

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds005003/versions/2.0.0>: "Retrospective Task/Rest fMRI Data from Tumor Patients" |
| Version | snapshot `2.0.0`, dataset git commit `143e1d3b0d288606dab168716efaefcfbba81fc2` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file also matches the snapshot's own content key (git-annex `MD5E` key or git blob id) |
| Retrieved | 2026-10-24 |
| Licence | **CC0-1.0** |
| DOI | 10.18112/openneuro.ds005003.v2.0.0 |
| Catalog | [`catalog/openneuro-ds005003.toml`](../../catalog/openneuro-ds005003.toml) |

## Licence evidence
`dataset_description.json` of snapshot 2.0.0 (in the collection): `"License": "CC0"`. Its `HowToAcknowledge` asks to cite doi:10.1016/j.nic.2017.06.011 and doi:10.1371/journal.pone.0236423 and to acknowledge the accession ds005003.

## Citation
Leuthardt EC, Shimony JS, Snyder AZ, Dierker D, Park KY. Retrospective Task/Rest fMRI Data from Tumor Patients. OpenNeuro ds005003 v2.0.0, doi:10.18112/openneuro.ds005003.v2.0.0; with doi:10.1016/j.nic.2017.06.011 and doi:10.1371/journal.pone.0236423.

## Selection
Of the 42 patients, most have minimal sidecars (no `SliceTiming`, no phase encoding: RS007, RS009, RS019, RS028, …); RS001 has complete metadata and a large tumour (`patient_demographics.csv`, in the collection: "RS 001, 31, M, …, Rght frontal lobe, 70, Oligodendroglioma"). The dataset has no tumour masks.

## Checked after the fetch
- **Scanner:** Siemens TrioTim, 3 T, in every sidecar.
- **T1w:** MPRAGE, 144 × 256 × 256 at 1.2 × 0.98 × 0.98 mm (sagittal), scaled int16, TR 1.9 s, TI 0.9 s.
- **T2w:** 2D T2 BLADE, 320 × 320 × 30 at 0.72 × 0.72 mm, **5 mm slices 6 mm apart**, scaled int16.
- **BOLD:** rest and motor runs of 64 × 64 × 36 × 80, 3.9 × 3.9 × 4 mm, TR 2.6 s, 36 slices interleaved (slice 1 first) within 2.52 s, `ep2d_pace` (prospective motion correction), `PhaseEncodingDirection` j-, `TotalReadoutTime` 0.0435 s; no field map.
- Every image read to its end: complete.

## Defacing
OpenNeuro: "affirmed defaced". Checked on the fetched files:

| File | Result | The site may show |
|---|---|---|
| `sub-RS001/ses-1/anat/sub-RS001_ses-1_T1w.nii.gz` | defaced: the face cut away just below the brows (the brow ridge and the upper orbits remain); no eyes, nose or mouth | the head |
| `sub-RS001/ses-1/anat/sub-RS001_ses-1_T2w.nii.gz` | defaced: the cut runs at the eyes; no nose or mouth | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 5 | 10.4 KB |
| full | 5 | 37.7 MB |
| **total** | **10** | **37.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds005003/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds005003.toml`](../../catalog/openneuro-ds005003.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.3 KB | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `patient_demographics.csv` | full | 3.0 KB | Tumour location, size and pathology per patient (RS 001: right frontal lobe, 70 mL, oligodendroglioma). |
| `sub-RS001/ses-1/anat/sub-RS001_ses-1_T1w.nii.gz` | full | 10.6 MB | MPRAGE (TR 1.9 s, TI 0.9 s) of a brain with a 70 mL frontal glioma: brain extraction, segmentation and template registration with a lesion. |
| `sub-RS001/ses-1/anat/sub-RS001_ses-1_T1w.json` | smoke | 2.2 KB | BIDS sidecar. |
| `sub-RS001/ses-1/anat/sub-RS001_ses-1_T2w.nii.gz` | full | 3.2 MB | Axial 2D T2 BLADE turbo spin echo: 30 slices of 5 mm with 1 mm gaps on a 320 matrix (strongly anisotropic); gliomas are usually hyperintense on T2. |
| `sub-RS001/ses-1/anat/sub-RS001_ses-1_T2w.json` | smoke | 2.8 KB | BIDS sidecar. |
| `sub-RS001/ses-1/func/sub-RS001_ses-1_task-rest_bold.nii.gz` | full | 11.9 MB | Rest BOLD, TR 2.6 s, 36 slices of 4 mm interleaved odd-first, ep2d_pace (prospective motion correction at the scanner), PhaseEncodingDirection j-. |
| `sub-RS001/ses-1/func/sub-RS001_ses-1_task-rest_bold.json` | smoke | 2.0 KB | BIDS sidecar. |
| `sub-RS001/ses-1/func/sub-RS001_ses-1_task-motor_bold.nii.gz` | full | 12.0 MB | Motor-task BOLD, same protocol. |
| `sub-RS001/ses-1/func/sub-RS001_ses-1_task-motor_bold.json` | smoke | 2.0 KB | BIDS sidecar. |
