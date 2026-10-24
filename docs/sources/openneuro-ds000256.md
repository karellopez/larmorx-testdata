# openneuro-ds000256

The data panel's **child with graded head motion**: a 7.5-year-old (sub-CTS203, Siemens Trio 3 T) whose three rest runs span little to extreme motion, with a low-quality 0.8 mm T1w, a T2w and a phase difference whose echo times are listed in reverse. See [`../panel.md`](../panel.md).

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds000256/versions/00002>: "Behavioral interventions for reducing head motion during MRI scans in children" |
| Version | snapshot `00002`, dataset git commit `f93025abee62a851fe5806abaf2bff89845b29e9` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file also matches the snapshot's own content key (git-annex `MD5E` key or git blob id) |
| Retrieved | 2026-10-24 |
| Licence | **PDDL-1.0** |
| Catalog | [`catalog/openneuro-ds000256.toml`](../../catalog/openneuro-ds000256.toml) |

## Licence evidence
`dataset_description.json` of snapshot 00002 (in the collection): `"License": "PDDL (http://opendatacommons.org/licenses/pddl/)"`: the Open Data Commons Public Domain Dedication and Licence, recorded as PDDL-1.0. The snapshot has no DOI.

## Citation
Greene DJ, Koller JM, Hampton JM, Wesevich V, Van AN, Nguyen AL, Hoyt CR, McIntyre L, Earl EA, Klein RL, Shimony JS, Petersen SE, Schlaggar BL, Fair DA, Dosenbach NUF (2018). Behavioral interventions for reducing head motion during MRI scans in children. NeuroImage 171:234–245. Dataset: OpenNeuro ds000256, snapshot 00002.

## Selection
The dataset's own MRIQC table (`derivatives/mriqc/bold.csv`, in the collection) ranks every child's runs by mean framewise displacement. sub-CTS203 has seven rest runs from 0.15 to 4.97 mm; the three taken span the range on one child, one scanner and one protocol: `restbaseline` (mean FD 0.15 mm, tSNR 48.8), `restfixationfixed` (1.60 mm, tSNR 16.2) and `restfixationnofeedback` (4.97 mm, tSNR 9.1). The T1w's MRIQC metrics (`T1w.csv`): SNR 6.6, CNR 1.57, CJV 0.80.

## Checked after the fetch
- **Scanner:** Siemens TrioTim, 3 T, in every sidecar (the top-level task sidecars are inherited by the runs).
- **BOLD:** three runs of 64 × 64 × 32 × 164 at 4 mm, TR 2.5 s, 32 slices interleaved (slice 1 first), `PhaseEncodingDirection` j-, `TotalReadoutTime` 0.0372 s.
- **T1w** and **T2w:** 224 × 256 × 256 at 0.8 mm, scaled int16; the T1w shows strong ringing from motion.
- **Phase difference:** 64 × 64 × 32 at 4 mm, scaled int16 (slope 2, intercept −4096), **`EchoTime1` 7.65 ms > `EchoTime2` 5.19 ms** (the magnitudes' sidecars agree: magnitude1 7.65 ms, magnitude2 5.19 ms), no `IntendedFor`: fMRIPrep does not use it.
- Every image read to its end: complete.

## Defacing
The README: "Pydeface was used on all anatomical images". Checked on the fetched files:

| File | Result | The site may show |
|---|---|---|
| `sub-CTS203/anat/sub-CTS203_T1w.nii.gz` | defaced with pydeface: the face cut away below the brow; no nose, mouth or eyes | the head |
| `sub-CTS203/anat/sub-CTS203_T2w.nii.gz` | defaced with pydeface: the cut runs through the eyes; no nose or mouth | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 13 | 212.9 KB |
| full | 10 | 87.7 MB |
| **total** | **23** | **87.9 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds000256/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds000256.toml`](../../catalog/openneuro-ds000256.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 1.3 KB | BIDS dataset description; its License field (PDDL) is the licence evidence. |
| `participants.tsv` | smoke | 668 B | Ages and sexes (sub-CTS203: 7.51 y). |
| `task-restbaseline_bold.json` | smoke | 1.8 KB | Top-level sidecar inherited by the restbaseline run. |
| `task-restfixationfixed_bold.json` | smoke | 1.7 KB | Top-level sidecar inherited by the restfixationfixed run. |
| `task-restfixationnofeedback_bold.json` | smoke | 1.7 KB | Top-level sidecar inherited by the restfixationnofeedback run. |
| `sub-CTS203/func/sub-CTS203_task-restbaseline_bold.nii.gz` | full | 19.3 MB | Child rest BOLD with little motion (MRIQC mean FD 0.15 mm, tSNR 48.8): the reference of the motion series. TR 2.5 s, 32 slices, interleaved odd-first. |
| `sub-CTS203/func/sub-CTS203_task-restbaseline_bold.json` | smoke | 18.5 KB | BIDS sidecar (dcmstack metadata, SliceTiming). |
| `sub-CTS203/func/sub-CTS203_task-restfixationfixed_bold.nii.gz` | full | 19.2 MB | Same child, strong motion (MRIQC mean FD 1.60 mm, tSNR 16.2). |
| `sub-CTS203/func/sub-CTS203_task-restfixationfixed_bold.json` | smoke | 18.6 KB | BIDS sidecar. |
| `sub-CTS203/func/sub-CTS203_task-restfixationnofeedback_bold.nii.gz` | full | 19.6 MB | Same child, extreme motion (MRIQC mean FD 4.97 mm, tSNR 9.1): where head-motion correction and boldref estimation are most likely to diverge. |
| `sub-CTS203/func/sub-CTS203_task-restfixationnofeedback_bold.json` | smoke | 18.5 KB | BIDS sidecar. |
| `sub-CTS203/anat/sub-CTS203_T1w.nii.gz` | full | 15.7 MB | 0.8 mm MPRAGE of a 7.5-year-old, low quality (MRIQC SNR 6.6, CNR 1.57, CJV 0.80). |
| `sub-CTS203/anat/sub-CTS203_T1w.json` | smoke | 66.2 KB | BIDS sidecar (66 KB, dcmstack metadata). |
| `sub-CTS203/anat/sub-CTS203_T2w.nii.gz` | full | 13.3 MB | 0.8 mm T2-SPACE of the same child. |
| `sub-CTS203/anat/sub-CTS203_T2w.json` | smoke | 66.5 KB | BIDS sidecar. |
| `sub-CTS203/fmap/sub-CTS203_phasediff.nii.gz` | full | 217.9 KB | Siemens phase difference, 4 mm, no IntendedFor; its sidecar gives EchoTime1 7.65 ms > EchoTime2 5.19 ms (the opposite of the usual order). |
| `sub-CTS203/fmap/sub-CTS203_phasediff.json` | smoke | 13.9 KB | BIDS sidecar with the reversed echo times. |
| `sub-CTS203/fmap/sub-CTS203_magnitude1.nii.gz` | full | 123.4 KB | Magnitude (its sidecar EchoTime 7.65 ms). |
| `sub-CTS203/fmap/sub-CTS203_magnitude1.json` | smoke | 1.8 KB | BIDS sidecar. |
| `sub-CTS203/fmap/sub-CTS203_magnitude2.nii.gz` | full | 128.7 KB | Magnitude (its sidecar EchoTime 5.19 ms). |
| `sub-CTS203/fmap/sub-CTS203_magnitude2.json` | smoke | 1.8 KB | BIDS sidecar. |
| `derivatives/mriqc/bold.csv` | full | 134.1 KB | The dataset's MRIQC BOLD metrics (mean FD per run): the evidence for the motion grading. |
| `derivatives/mriqc/T1w.csv` | full | 33.0 KB | The dataset's MRIQC T1w metrics (SNR, CNR, CJV). |
