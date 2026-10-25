# openneuro-ds002422

The data panel's **1.5 T** subject: a 75-year-old man (sub-02) on a Siemens Avanto: an MPRAGE stored as float32, a rest run and two arithmetic-task runs that cover only a 79 mm slab, and two phase-difference field maps linked by `IntendedFor`. See [`../panel.md`](../panel.md).

| | |
|---|---|
| Origin | OpenNeuro <https://openneuro.org/datasets/ds002422/versions/1.1.0>: "fMRI: resting state and arithmetic task" |
| Version | snapshot `1.1.0`, dataset git commit `4eadb371d5f5118c5764762ac2e3f4b619d11e00` |
| URLs | S3 object versions of the snapshot (`?versionId=`), with the snapshot's file URL as fallback |
| Integrity | SHA-256 in the catalog; every file also matches the snapshot's own content key (git-annex `MD5E` key or git blob id) |
| Retrieved | 2026-10-24 |
| Licence | **CC0-1.0** |
| DOI | 10.18112/openneuro.ds002422.v1.1.0 |
| Catalog | [`catalog/openneuro-ds002422.toml`](../../catalog/openneuro-ds002422.toml) |

## Licence evidence
`dataset_description.json` of snapshot 1.1.0 (in the collection): `"License": "CC0"`; `HowToAcknowledge`: "This dataset was provided by Ya. Panikratova, A. Tomyshev, E. Pechenkova, and R. Vlasova".

## Citation
Panikratova Y, Tomyshev A, Pechenkova E, Vlasova R. fMRI: resting state and arithmetic task. OpenNeuro ds002422 v1.1.0, doi:10.18112/openneuro.ds002422.v1.1.0.

## Selection
The research survey of every public OpenNeuro MRI dataset (`tools/panel-survey/sweep.py`) found eleven that record 1.5 T; this is the only clean one with complete BOLD metadata (the GE 1.5 T candidates have unreliable orientation or slice timing; the Philips one has neither slice timing nor phase encoding). Subject 02 is its oldest (75, `participants.tsv`). Both task runs are taken so that every `IntendedFor` target of the first field map exists.

## Checked after the fetch
- **Scanner:** the top-level `T1w.json` and every BOLD sidecar give Siemens Avanto, 1.5 T. The field-map sidecars are minimal (`EchoTime1` 4.76 ms, `EchoTime2` 9.52 ms, `IntendedFor`); the magnitudes have none.
- **T1w:** `sub-02_T1w.nii`, uncompressed, 256 × 256 × 176, **float32** (the proposal's open point: confirmed), 0.977 × 0.977 × 1 mm, PSR storage order, TR 1.9 s, TI 1.1 s.
- **Rest BOLD:** 64 × 64 × 36 × 200, 3.59 × 3.59 × 3.78 mm (3.6 mm slices), TR 3.56 s, `DelayTime` 0.5 s, 36 slices interleaved (slice 1 first) within 2.99 s, `PhaseEncodingDirection` j-, `TotalReadoutTime` 0.0284 s; qform and sform codes 2.
- **Task BOLD:** two runs of 64 × 64 × 24 × 210, 3 × 3 × 3.3 mm, TR 2.1 s: 24 slices, a 79 mm slab.
- **Field maps:** uncompressed `.nii`, uint16; the phase differences scaled (slope 2, intercept −4096); `run-01` names both task runs, `run-02` the rest run.
- Every image read to its end: complete.

## Defacing
The dataset states nothing about defacing (no README; not affirmed on OpenNeuro). Checked on the fetched file:

| File | Result | The site may show |
|---|---|---|
| `sub-02/anat/sub-02_T1w.nii` | defaced: the face cut away below the brow; no nose, mouth or eyes | the head |


## Files

| Tier | Files | Size |
|---|---:|---:|
| smoke | 8 | 8.4 KB |
| full | 10 | 132.7 MB |
| **total** | **18** | **132.7 MB** |

Sizes are in decimal units (1 MB = 10^6 bytes). Paths are relative to the collection's root in the catalog (`openneuro/ds002422/`). SHA-256, URLs and tags are in [`catalog/openneuro-ds002422.toml`](../../catalog/openneuro-ds002422.toml). Every file is tagged `panel`.

| File | Tier | Size | Why it is in the set |
|---|---|---:|---|
| `dataset_description.json` | smoke | 883 B | BIDS dataset description; its License field (CC0) is the licence evidence. |
| `participants.tsv` | smoke | 620 B | Ages and sexes (sub-02: 75, M). |
| `T1w.json` | smoke | 839 B | Top-level T1w sidecar (MagneticFieldStrength 1.5, Avanto), inherited by sub-02_T1w.nii. |
| `sub-02/anat/sub-02_T1w.nii` | full | 46.1 MB | 1.5 T MPRAGE (TR 1.9 s, TI 1.1 s, 256 x 256 x 176 at 0.98 x 0.98 x 1 mm), an uncompressed float32 .nii in PSR storage order (checked after the fetch): the panel's low-field anatomy. |
| `sub-02/func/sub-02_task-rest_bold.nii.gz` | full | 33.9 MB | 1.5 T rest BOLD, TR 3.56 s, 36 slices of 3.6 mm (gap 0.18 mm), interleaved odd-first; acquisition (2.99 s) shorter than the TR. |
| `sub-02/func/sub-02_task-rest_bold.json` | smoke | 1.8 KB | BIDS sidecar (SliceTiming, PhaseEncodingDirection j-, TotalReadoutTime). |
| `sub-02/func/sub-02_task-arithm_run-01_bold.nii.gz` | full | 25.6 MB | 1.5 T task BOLD, TR 2.1 s, 24 slices of 3 mm (gap 0.3 mm): partial brain coverage (79 mm slab). |
| `sub-02/func/sub-02_task-arithm_run-01_bold.json` | smoke | 2.0 KB | BIDS sidecar. |
| `sub-02/func/sub-02_task-arithm_run-02_bold.nii.gz` | full | 25.6 MB | Second task run; included so that every IntendedFor target of the run-01 field map exists. |
| `sub-02/func/sub-02_task-arithm_run-02_bold.json` | smoke | 2.0 KB | BIDS sidecar. |
| `sub-02/fmap/sub-02_run-01_phasediff.nii` | full | 197.0 KB | 1.5 T GRE phase difference (EchoTime1 4.76 ms, EchoTime2 9.52 ms), IntendedFor both task runs; uncompressed. |
| `sub-02/fmap/sub-02_run-01_phasediff.json` | smoke | 189 B | Minimal sidecar: EchoTime1, EchoTime2, IntendedFor only. |
| `sub-02/fmap/sub-02_run-01_magnitude1.nii` | full | 197.0 KB | Magnitude, first echo (no sidecar). |
| `sub-02/fmap/sub-02_run-01_magnitude2.nii` | full | 197.0 KB | Magnitude, second echo (no sidecar). |
| `sub-02/fmap/sub-02_run-02_phasediff.nii` | full | 295.3 KB | Phase difference with the rest run's geometry, IntendedFor the rest BOLD. |
| `sub-02/fmap/sub-02_run-02_phasediff.json` | smoke | 111 B | Minimal sidecar. |
| `sub-02/fmap/sub-02_run-02_magnitude1.nii` | full | 295.3 KB | Magnitude, first echo. |
| `sub-02/fmap/sub-02_run-02_magnitude2.nii` | full | 295.3 KB | Magnitude, second echo. |
