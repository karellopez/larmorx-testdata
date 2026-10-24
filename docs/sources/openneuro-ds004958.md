# openneuro-ds004958

The data panel's **multiband-8** subject: the HCP/ABCD-style Siemens Prisma protocol of FreeSurfer's own maintenance dataset, in a 68-year-old woman (sub-fsm64ps): a 600-volume rest run at TR 0.8 s with its single-band reference, a spin-echo field-map pair and a GRE phase difference (neither linked to the BOLD), a navigated four-echo MPRAGE, a 3 T MP2RAGE and a T2-SPACE. See [`../panel.md`](../panel.md).

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds004958/versions/1.0.0>: "The FreeSurfer Maintenance Dataset" |
| Version | snapshot `1.0.0`, dataset git commit `43b3eaecc10fc6d7a1d394d1eabafb4f6d8a22bb` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file also matches the snapshot's own content key (git-annex `MD5E` key or git blob id; `tools/panel-survey/fetch_new.py`) |
| Retrieved | 2026-10-24 |
| Licence | **CC0-1.0** |
| DOI | 10.18112/openneuro.ds004958.v1.0.0 |
| Catalog | [`catalog/openneuro-ds004958.toml`](../../catalog/openneuro-ds004958.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.0.0 (in the collection): `"License": "CC0"`. The dataset gives no `HowToAcknowledge`.

## Citation
Greve DN, Fischl B. The FreeSurfer Maintenance Dataset. OpenNeuro ds004958 v1.0.0, doi:10.18112/openneuro.ds004958.v1.0.0 (FreeSurfer maintenance grant R01EB023281; <https://surfer.nmr.mgh.harvard.edu/fswiki/FsmData>).

## Selection, and a defect of the published data
The proposal chose **sub-fsm02cd** (25, F). After the fetch, its rest BOLD turned out to be **truncated as published**: the header promises 104 × 104 × 72 × 563 uint16 values (876.9 MB), but the gzip stream ends without its end-of-stream marker after 158.3 MB, 101.7 volumes; the file is exactly 109 MiB (114,294,784 bytes), the mark of an interrupted upload, and it matches the snapshot's git-annex key, so it is what OpenNeuro stores. Every other file of that subject is complete. A survey of every subject's run (`tools/panel-survey/fsm_bold.py`: listing sizes and the first 64 KiB of each header) showed it is the only truncated one (compression ratio 7.7 where the complete uint16 runs give 1.3), and two more quirks: **sub-fsm11ni's and sub-fsm54jc's 50-volume `task-rest_bold.nii.gz` are phase images** (int16, `ImageType` `P`, `PHASE` in their sidecars), and sub-fsm07tz, sub-fsm25na, sub-fsm46th and sub-fsm72kl have no GRE magnitude images.

**sub-fsm64ps** (68, F) has the smallest complete magnitude run (600 volumes, 660.6 MB) and every file the proposal wanted (`tools/panel-survey/fsm_collection.py` moved the collection). Only the first echo's magnitude of the four-echo MPRAGE is taken as T1w (fMRIPrep collects every `part-mag` T1w and would average the four echoes as four runs), with the four echoes' RMS image (FreeSurfer's usual input; its `T1wRMS` suffix is not BIDS, so fMRIPrep ignores it). The `part-mag`/`part-phase` sbrefs, the multi-echo GRE, the MP2RAGE inversions and T1 map and the diffusion runs are left out.

## Checked after the fetch
- **Scanner:** Siemens Prisma_fit, 3 T, in every sidecar.
- **BOLD:** 104 × 104 × 72 × **600** uint16 at 2 mm (the header and the sidecar's `dcmmeta_shape` agree), TR 0.8 s, `MultibandAccelerationFactor` 8 (72 slices, 9 distinct slice times), `PhaseEncodingDirection` j-, `TotalReadoutTime` 0.0597 s, `ImageType` M (magnitude). **sbref:** 104 × 104 × 72 uint16. The README's "50-repetition resting state" describes neither (the 50-volume runs are the phase images above).
- **Spin-echo pair:** 104 × 104 × 72 × 3 each, AP (j-) and PA (j), the BOLD's readout; **GRE:** 64 × 64 × 72 at 3 × 3 × 2 mm, `EchoTime1` 4.92 ms, `EchoTime2` 7.38 ms, phasediff scaled (slope 2, intercept −4096). No field map has `IntendedFor` or `B0FieldIdentifier`: fMRIPrep uses none of them.
- **Anatomy:** MPRAGE echo 1 and RMS 176 × 256 × 256 int16 (TR 2.53 s, TI 1.25 s), UNIT1 176 × 240 × 256, T2-SPACE 176 × 256 × 256.
- Every image read to its end: complete.

## Defacing
The README: "All anatomical data was defaced with mideface". Checked on the fetched files:

| File | Result | The site may show |
|---|---|---|
| `…_acq-mprageVnav_echo-1_part-mag_T1w.nii.gz` | defaced with MiDeFace: the face's surface replaced by a smooth shell bearing the tool's watermark; no eyes, lips or nose detail | the head |
| `…_acq-mprageVnav_T1wRMS.nii.gz` | the same | the head |
| `…_acq-mp2rage_UNIT1.nii.gz` | the same: sagittal slices across the face's width show noise where the face was, no nose or lip profile (its noisy background defeats a surface rendering) | the head |
| `…_acq-t2spaceVnav_T2w.nii.gz` | the same as the T1w | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 13 | 136.5 KB |
| full | 11 | 727.3 MB |
| **total** | **24** | **727.4 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds004958/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds004958.toml`](../../catalog/openneuro-ds004958.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 524 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `participants.tsv` | smoke | 879 B | Ages and sexes (sub-fsm64ps: 68, F). |
| `sub-fsm64ps/func/sub-fsm64ps_task-rest_bold.nii.gz` | full | 660.6 MB | Multiband-8 rest BOLD, 104x104x72x600 at 2 mm (uint16; dcmstack shape in the sidecar), TR 0.8 s, PhaseEncodingDirection j-, TotalReadoutTime 0.0597 s, interleaved within band (9 distinct slice times). The panel's highest acceleration. |
| `sub-fsm64ps/func/sub-fsm64ps_task-rest_bold.json` | smoke | 100.2 KB | BIDS sidecar of the rest BOLD (95 KB, dcmstack metadata included). |
| `sub-fsm64ps/func/sub-fsm64ps_task-rest_sbref.nii.gz` | full | 1.2 MB | Single-band reference of the rest BOLD (fMRIPrep's boldref source). |
| `sub-fsm64ps/func/sub-fsm64ps_task-rest_sbref.json` | smoke | 4.1 KB | BIDS sidecar of the sbref. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-se_dir-AP_epi.nii.gz` | full | 3.7 MB | HCP SpinEchoFieldMap_AP (j-, TotalReadoutTime 0.0597 s, the BOLD's readout); no IntendedFor/B0FieldIdentifier, so fMRIPrep does not use it. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-se_dir-AP_epi.json` | smoke | 4.8 KB | BIDS sidecar of the AP spin-echo field map. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-se_dir-PA_epi.nii.gz` | full | 3.6 MB | Reversed-blip partner (PhaseEncodingDirection j). |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-se_dir-PA_epi.json` | smoke | 4.8 KB | BIDS sidecar of the PA spin-echo field map. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-gre_magnitude1.nii.gz` | full | 364.1 KB | GRE field-map magnitude, first echo. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-gre_magnitude1.json` | smoke | 3.0 KB | BIDS sidecar of magnitude1. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-gre_magnitude2.nii.gz` | full | 359.6 KB | GRE field-map magnitude, second echo. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-gre_magnitude2.json` | smoke | 3.0 KB | BIDS sidecar of magnitude2. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-gre_phasediff.nii.gz` | full | 472.2 KB | GRE phase difference (EchoTime1 4.92 ms, EchoTime2 7.38 ms, PhaseEncodingDirection i): the same session has both field-map kinds, so the two SDC methods can be compared on one subject. |
| `sub-fsm64ps/fmap/sub-fsm64ps_acq-gre_phasediff.json` | smoke | 3.9 KB | BIDS sidecar of the phase difference. |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-mprageVnav_echo-1_part-mag_T1w.nii.gz` | full | 14.5 MB | 4-echo MPRAGE with volumetric navigators, echo-1 magnitude: the only T1w file of the session in the panel, so fMRIPrep (which collects every part-mag T1w) sees one T1w. |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-mprageVnav_echo-1_part-mag_T1w.json` | smoke | 2.3 KB | BIDS sidecar of the echo-1 MPRAGE. |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-mprageVnav_T1wRMS.nii.gz` | full | 13.7 MB | Root-mean-square combination of the 4 MPRAGE echoes (FreeSurfer's usual input; non-BIDS suffix, ignored by fMRIPrep). |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-mprageVnav_T1wRMS.json` | smoke | 3.1 KB | BIDS sidecar of the RMS image. |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-mp2rage_UNIT1.nii.gz` | full | 17.4 MB | 3 T MP2RAGE uniform image (UNIT1, TI 0.7/2.5 s): MP2RAGE contrast and its noisy background at 3 T (the 7 T one is ds005454). |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-mp2rage_UNIT1.json` | smoke | 3.0 KB | BIDS sidecar of the UNIT1 image. |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-t2spaceVnav_T2w.nii.gz` | full | 11.5 MB | T2-SPACE with navigators (fMRIPrep/FreeSurfer T2w input). |
| `sub-fsm64ps/anat/sub-fsm64ps_acq-t2spaceVnav_T2w.json` | smoke | 3.0 KB | BIDS sidecar of the T2w. |
