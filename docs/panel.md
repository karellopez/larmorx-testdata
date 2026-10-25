# The data panel

larmorx validates and shows every tool on **one fixed, varied and hard set of shareable data**, so
that no tool's evidence rests on easy data: field strengths of 1.5 T, 3 T and 7 T; Siemens, GE and
Philips scanners; single-band, multiband (4 and 8), multi-echo and sparse BOLD; every kind of field
map; MPRAGE, MP2RAGE, T2w and FLAIR anatomy; two children and four older adults; a brain tumour
and a stroke with its manual lesion mask; strong head motion and low quality. It was proposed after
a metadata survey of every public OpenNeuro MRI dataset and approved by the user on 2026-10-24
(larmorx's decision log: a fixed data panel for every tool, 2026-10-23).

The panel is fourteen subjects, one per dataset. Its machine-readable definition is
[`panel.toml`](../panel.toml) (what each dataset adds, the criteria it covers, its fMRIPrep oracle
run, the defacing check of each anatomical image); its files are the catalog's files tagged `panel`
(images, sidecars, dataset descriptions and tables alike, so each subject is a complete BIDS
subset). The tables below are generated from both (`tools/panel-survey/panel_doc.py`).

## Fetch it

```bash
python -m larmorx_testdata fetch --tier full --tag panel      # 219 files, 2.35 GB
python -m larmorx_testdata verify --tier full --tag panel     # re-hash every file
```

```python
import larmorx_testdata as td

for ds in td.panel():                 # the fourteen datasets, in the order below
    ds.id, ds.subject, ds.role, ds.covers, ds.collection.licence
    paths = [td.get(e) for e in ds.files()]
```

The images are in the `full` tier: the panel stays out of CI and of the `standard` tier's budget.

## The datasets

<!-- generated: datasets -->
| # | Dataset (subject) | What it adds | Licence | Files | Size | fMRIPrep oracle run |
|---:|---|---|---|---:|---:|---|
| 1 | [ds000005](sources/openneuro-ds000005.md) (sub-01) | fMRIPrep's own test subject: single-band BOLD without slice timing or a field map, 4 mm slices; every tool's reference case. | PDDL-1.0 | 7 | 100.4 MB | `ds000005-sub-01-noreconall` |
| 2 | [ds001600](sources/openneuro-ds001600.md) (sub-1) | Field maps of every Siemens kind on one subject: phase difference, two phases, and a reversed-phase-encoding pair on mismatched grids; 5-volume runs. | CC-BY-SA | 41 | 16.2 MB | `ds001600-sub-1-noreconall` |
| 3 | [ds005040](sources/openneuro-ds005040.md) (sub-002) | Philips: a reversed-phase-encoding pair linked by IntendedFor, ascending slices, strongly scaled integers, a 63-volume run. | CC0-1.0 | 10 | 24.0 MB | `ds005040-sub-002-noreconall` |
| 4 | [ds005752](sources/openneuro-ds005752.md) (sub-ON01016) | GE: a direct field map in Hz that no BOLD names (fMRIPrep does not use it), an IR-FSPGR T1w, interleaved slices. | CC0-1.0 | 12 | 60.0 MB | `ds005752-sub-ON01016-noreconall` |
| 5 | [ds005454](sources/openneuro-ds005454.md) (sub-16) | 7 T: a 0.8 mm MP2RAGE (denoised and raw uniform image), multiband-4 BOLD at 1.4 mm with 280 volumes, a phase difference linked by B0FieldIdentifier. | CC-BY-4.0 | 15 | 654.8 MB | `ds005454-sub-16-noreconall` |
| 6 | [ds004958](sources/openneuro-ds004958.md) (sub-fsm64ps, 68 y, F) | The HCP/ABCD-style protocol of FreeSurfer's maintenance dataset: multiband-8 BOLD (600 volumes, TR 0.8 s) with its sbref, a spin-echo pair and a GRE phase difference (neither linked), 3 T MP2RAGE, a navigated multi-echo MPRAGE and T2-SPACE, in an older adult. | CC0-1.0 | 24 | 727.4 MB | `ds004958-sub-fsm64ps-noreconall` |
| 7 | [ds002422](sources/openneuro-ds002422.md) (sub-02, 75 y, M) | 1.5 T: an older adult's MPRAGE (float32, PSR), a rest run and two task runs covering a 79 mm slab, two phase-difference maps linked by IntendedFor. | CC0-1.0 | 18 | 132.7 MB | `ds002422-sub-02-noreconall` |
| 8 | [ds000256](sources/openneuro-ds000256.md) (sub-CTS203, 7.5 y) | A 7.5-year-old: three rest runs of graded head motion (MRIQC mean FD 0.15, 1.60, 4.97 mm), a low-quality 0.8 mm T1w, a T2w, a phase difference whose EchoTime1 is the longer. | PDDL-1.0 | 23 | 87.9 MB | `ds000256-sub-CTS203-noreconall` |
| 9 | [ds000228](sources/openneuro-ds000228.md) (sub-pixar008, 3.5 y, F) | A 3.5-year-old: a small head with immature contrast, an oblique field of view, BOLD in descending slice order. | CC0-1.0 | 7 | 34.7 MB | `ds000228-sub-pixar008-noreconall` |
| 10 | [ds003592](sources/openneuro-ds003592.md) (sub-280, ses-1, 82 y, F) | An 82-year-old: three-echo BOLD with no field map and no phase-encoding metadata, a 0.42 x 0.42 x 3 mm FLAIR. | CC0-1.0 | 12 | 138.8 MB | `ds003592-sub-280-noreconall` |
| 11 | [ds005003](sources/openneuro-ds005003.md) (sub-RS001, ses-1, 31 y, M) | A 70 mL right frontal oligodendroglioma: brain extraction, segmentation and registration with a mass lesion; a T2w of 5 mm slices 6 mm apart. | CC0-1.0 | 10 | 37.7 MB | `ds005003-sub-RS001-noreconall` |
| 12 | [ds004173](sources/openneuro-ds004173.md) (sub-603309, 64.6 y, F) | The same MPRAGE three times in one session: still, slight and strong instructed head motion (rated 1, 2, 3); fMRIPrep merges the three into its T1w template. | CC0-1.0 | 9 | 34.7 MB | `ds004173-sub-603309-noreconall` (--anat-only) |
| 13 | [ds002603](sources/openneuro-ds002603.md) (sub-01) | Philips multiband: the same task single-band (TR 2 s) and multiband-4 (TR 0.55 s, 588 volumes), each with its own reversed-phase-encoding EPI, and a phase difference that names both runs (and two runs outside the panel). | CC0-1.0 | 16 | 246.8 MB | `ds002603-sub-01-noreconall` |
| 14 | [ds004884](sources/openneuro-ds004884.md) (sub-M2079, ses-217, 58 at the stroke, M) | A chronic left-hemisphere stroke (176 mL) with the authors' manual lesion mask; a sparse picture-naming run (TR 10 s) and a rest run. | CC0-1.0 | 15 | 50.7 MB | `ds004884-sub-M2079-noreconall` |
| | **Total** | | | **219** | **2,346.9 MB** | |
<!-- end: datasets -->

The five datasets that already had an fMRIPrep 25.2.6 oracle run (1–5) joined with every file of
their collections. ds000228 and ds003592 gained their subjects' BOLD (and ds003592 a FLAIR); the
other seven are new collections. ds002603 was the proposal's optional extra (a second multiband
vendor) and ds004884 the stroke it named as the alternative to its tumour-only panel; the user
approved both with the twelve.

## Coverage

`x`: the dataset covers the criterion (`panel.toml`, `covers`).

<!-- generated: coverage -->
| Criterion | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | Datasets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| **Field** | | | | | | | | | | | | | | | |
| 1.5 T |  |  |  |  |  |  | x |  |  |  |  |  |  |  | 1 |
| 3 T | x | x | x | x |  | x |  | x | x | x | x | x | x | x | 12 |
| 7 T |  |  |  |  | x |  |  |  |  |  |  |  |  |  | 1 |
| **Vendor** | | | | | | | | | | | | | | | |
| Siemens | x | x |  |  | x | x | x | x | x | x | x | x |  | x | 11 |
| GE |  |  |  | x |  |  |  |  |  |  |  |  |  |  | 1 |
| Philips |  |  | x |  |  |  |  |  |  |  |  |  | x |  | 2 |
| **BOLD** | | | | | | | | | | | | | | | |
| Single-band BOLD | x | x | x | x |  |  | x | x | x |  | x |  | x | x | 10 |
| Multiband BOLD |  |  |  |  | x | x |  |  |  |  |  |  | x |  | 3 |
| Multi-echo BOLD |  |  |  |  |  |  |  |  |  | x |  |  |  |  | 1 |
| Sparse acquisition (TR far above the acquisition) |  |  |  |  |  |  |  |  |  |  |  |  |  | x | 1 |
| Short run (at most 63 volumes) |  | x | x |  |  |  |  |  |  |  |  |  |  | x | 3 |
| Long run (at least 280 volumes) |  |  |  |  | x | x |  |  |  |  |  |  | x |  | 3 |
| No slice timing | x |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| Ascending slices |  |  | x |  |  |  |  |  |  |  |  |  | x | x | 3 |
| Descending slices |  |  |  |  |  |  |  |  | x |  |  |  |  | x | 2 |
| Interleaved slices |  | x |  | x |  | x | x | x |  | x | x |  |  |  | 7 |
| **Field map** | | | | | | | | | | | | | | | |
| Reversed phase encoding field map |  | x | x |  |  | x |  |  |  |  |  |  | x |  | 4 |
| Phase-difference field map |  | x |  |  | x | x | x | x |  |  |  |  | x |  | 6 |
| Two-phase field map |  | x |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| Direct field map (Hz) |  |  |  | x |  |  |  |  |  |  |  |  |  |  | 1 |
| Field map not linked to the BOLD |  |  |  | x |  | x |  | x |  |  |  |  |  |  | 3 |
| No field map | x |  |  |  |  |  |  |  | x | x | x |  |  | x | 5 |
| **Anatomy** | | | | | | | | | | | | | | | |
| T1w MPRAGE (or TFE, FSPGR) | x | x | x | x |  | x | x | x | x | x | x | x | x | x | 13 |
| MP2RAGE |  |  |  |  | x | x |  |  |  |  |  |  |  |  | 2 |
| T2w |  |  |  |  |  | x |  | x |  |  | x |  | x | x | 5 |
| FLAIR |  |  |  |  |  |  |  |  |  | x |  |  |  |  | 1 |
| Strongly anisotropic voxels | x |  |  |  |  |  |  |  |  | x | x |  |  |  | 3 |
| **Population** | | | | | | | | | | | | | | | |
| Child |  |  |  |  |  |  |  | x | x |  |  |  |  |  | 2 |
| Older adult (64 or more) |  |  |  |  |  | x | x |  |  | x |  | x |  |  | 4 |
| Brain tumour |  |  |  |  |  |  |  |  |  |  | x |  |  |  | 1 |
| Stroke |  |  |  |  |  |  |  |  |  |  |  |  |  | x | 1 |
| Manual lesion mask |  |  |  |  |  |  |  |  |  |  |  |  |  | x | 1 |
| **Quality** | | | | | | | | | | | | | | | |
| Strong head motion (BOLD) |  |  |  |  |  |  |  | x |  |  |  |  |  |  | 1 |
| Strong head motion (T1w) |  |  |  |  |  |  |  |  |  |  |  | x |  |  | 1 |
| Low SNR or artefacts |  |  |  |  | x |  |  | x |  |  |  | x |  |  | 3 |
| **Pipeline** | | | | | | | | | | | | | | | |
| An fMRIPrep 25.2.6 oracle run (all fourteen done, exit 0) | x | x | x | x | x | x | x | x | x | x | x | x | x | x | 14 |
<!-- end: coverage -->

## What the panel covers thinly, and why

- **1.5 T on GE or Philips.** The only clean 1.5 T BOLD with complete metadata found on OpenNeuro is
  Siemens (ds002422). The GE 1.5 T candidates (ds003459, ds002236, ds003500) were rejected: ds003459
  was converted from Analyze files "as orientation files were not present", and its `SliceTiming`
  reaches the TR; the only Philips 1.5 T BOLD (ds002614) has neither slice timing nor phase-encoding
  metadata.
- **GE multiband, multi-echo on more than one vendor, a GE phase difference, multi-echo with
  multiband.** Not in the panel. ds005012 (GE HyperBand, multiband 6) was considered but costs
  315 MB per run; multi-echo multiband datasets (ds006926, ds008765, …) exceed 150 MB per echo set.
- **One tumour without a mask, one stroke with a mask drawn on another image.** The tumour masks of
  BTC_preop (ds001226) are misfiled (a folder `sub-PAT26` holds `sub-PAT31_…`, stored as an object
  of ds002080). ds004884's masks are all drawn on a T2w; the stroke's fMRIPrep run reads its mask
  resampled onto the T1w's grid (see [its page](sources/openneuro-ds004884.md)).
- **Ground truth.** Apart from ds004884's lesion mask and ds004173's expert motion scores, the
  panel has no manual segmentations; correctness is judged against the original programs and their
  own variability.
- **Ages and vendors for the first five.** No participants table was catalogued for ds000005,
  ds001600, ds005040, ds005454 and ds005752; ds000005's scanner is recorded by its study, not its
  files.

## Checked after the fetch

- **Integrity.** Every file was downloaded from its snapshot-pinned URL, hashed (SHA-256, in the
  catalog), and checked against the snapshot's own content key: the git-annex key (MD5) of an
  annexed file, the git blob id of a file kept in git (`tools/panel-survey/fetch_new.py`): all 219
  match. Every image was then read to its end and its size compared with its header
  (`check_headers.py`).
- **A truncated file upstream.** ds004958 sub-fsm02cd, the proposal's subject, has a rest BOLD that
  is **truncated as published** (its gzip stream ends after 101.7 of the 563 volumes its header
  promises; the file is exactly 109 MiB and matches the snapshot's own key). The panel takes
  sub-fsm64ps instead (the smallest complete run, 600 volumes; [its page](sources/openneuro-ds004958.md)).
  In the same dataset, the 50-volume `task-rest_bold` files of sub-fsm11ni and sub-fsm54jc are
  phase images. Every other image of the panel is complete.
- **The proposal's open points.** ds004958's volume count: 600 for sub-fsm64ps (header and sidecar
  agree; the README's "50-repetition" describes the phase runs). ds002422's T1w: float32, PSR.
  ds003592's vendor: a Siemens TimTrio (York University, site 2), from the data descriptor; its
  sidecars record none.
- **Sidecar facts** the proposal cites were read from the fetched sidecars and are stated, with
  what they are, on each dataset's [sources page](sources/README.md).
- **Defacing of every anatomical image** (26: T1w, T2w, FLAIR, in-plane T2, MP2RAGE uniform images,
  the RMS of a multi-echo MPRAGE): a mid-sagittal and a para-sagittal slice, and the head's surface
  seen from the front and the side at a low threshold (`deface_check.py`), or, where MP2RAGE's noisy
  background defeats a surface, sagittal slices across the face's width. **Every image is defaced**
  (the face cut away or zeroed, or replaced by MiDeFace's smooth shell) or has no face in its field
  of view; none shows eyes, a nose and a mouth. The verdict of each file is on its dataset's page
  and in `panel.toml` (`show = "head"`: the site may show the head, cropped to it). The renderings
  themselves are not kept: they could show what is left of a face.

## Licences and credits

Every dataset allows redistribution: ten CC0-1.0, two PDDL-1.0, one CC-BY-4.0 and one CC-BY-SA.
larmorx's documentation site prints each dataset's credit line, generated from this catalog,
under every example and every case explorer that shows it (larmorx `docs/figures.md`).

<!-- generated: credits -->
| Dataset | Licence | What it requires | Citation |
|---|---|---|---|
| ds000005 | PDDL-1.0 | none (public-domain dedication); the authors ask to be cited | Tom, S.M., Fox, C.R., Trepel, C., Poldrack, R.A. (2007). The neural basis of loss aversion in decision-making under risk. Science, 315(5811):515-8. Dataset: OpenNeuro ds000005 (OpenfMRI), snapshot 00001. |
| ds001600 | CC-BY-SA | attribution, and images adapted from it shared under CC BY-SA | Cieslak M., Elliott M., Satterthwaite T. Example Fieldmaps. OpenNeuro ds001600, version 1.0.0 (Siemens Prisma, University of Pennsylvania). |
| ds005040 (doi:10.18112/openneuro.ds005040.v1.2.0) | CC0-1.0 | none (public-domain dedication); cite the dataset | Cohen MS, Cao Q, Decety J. Political Moralization (PMM). OpenNeuro ds005040 v1.2.0, doi:10.18112/openneuro.ds005040.v1.2.0 |
| ds005752 (doi:10.18112/openneuro.ds005752.v2.1.0) | CC0-1.0 | none (public-domain dedication); cite the dataset | Nugent AC, Thomas AG, Mahoney M, Gibbons A, Smith JT, Charles AJ, Shaw JS, Stout JD, Namyst AM, Basavaraj A, Earl E, Riddle T, Snow J, Japee S, Pavletic AJ, Sinclair S, Roopchansingh V, Bandettini PA, Chung J (2022). The NIMH intramural healthy volunteer dataset: A comprehensive MEG, MRI, and behavioral resource. Scientific Data 9:518. doi:10.1038/s41597-022-01623-9. Dataset: OpenNeuro ds005752 v2.1.0, doi:10.18112/openneuro.ds005752.v2.1.0 |
| ds005454 (doi:10.18112/openneuro.ds005454.v1.0.0) | CC-BY-4.0 | attribution on every page that shows it, with the changes made | Sleight EC, Esteban O, Grouiller F. fMRIPrep boot camp -- 7T training dataset. OpenNeuro ds005454, version 1.0.0. doi:10.18112/openneuro.ds005454.v1.0.0 |
| ds004958 (doi:10.18112/openneuro.ds004958.v1.0.0) | CC0-1.0 | none (public-domain dedication); cite the dataset | Greve DN, Fischl B. The FreeSurfer Maintenance Dataset. OpenNeuro ds004958 v1.0.0, doi:10.18112/openneuro.ds004958.v1.0.0 (FreeSurfer Maintenance grant R01EB023281; https://surfer.nmr.mgh.harvard.edu/fswiki/FsmData) |
| ds002422 (doi:10.18112/openneuro.ds002422.v1.1.0) | CC0-1.0 | none (public-domain dedication); cite the dataset | Panikratova Y, Tomyshev A, Pechenkova E, Vlasova R. fMRI: resting state and arithmetic task. OpenNeuro ds002422 v1.1.0, doi:10.18112/openneuro.ds002422.v1.1.0 ("This dataset was provided by Ya. Panikratova, A. Tomyshev, E. Pechenkova, and R. Vlasova") |
| ds000256 | PDDL-1.0 | none (public-domain dedication); the authors ask to be cited | Greene DJ, Koller JM, Hampton JM, Wesevich V, Van AN, Nguyen AL, Hoyt CR, McIntyre L, Earl EA, Klein RL, Shimony JS, Petersen SE, Schlaggar BL, Fair DA, Dosenbach NUF (2018). Behavioral interventions for reducing head motion during MRI scans in children. NeuroImage 171:234-245, https://www.sciencedirect.com/science/article/pii/S1053811918300235. Dataset: OpenNeuro ds000256 v00002 |
| ds000228 (doi:10.18112/openneuro.ds000228.v1.1.1) | CC0-1.0 | none (public-domain dedication); cite the dataset | Richardson H, Lisandrelli G, Riobueno-Naylor A, Saxe R (2018). Development of the social brain from age three to twelve years. Nature Communications 9:1027. doi:10.1038/s41467-018-03399-2. Dataset: OpenNeuro ds000228 v1.1.1, doi:10.18112/openneuro.ds000228.v1.1.1 |
| ds003592 (doi:10.18112/openneuro.ds003592.v1.0.13) | CC0-1.0 | none (public-domain dedication); cite the dataset | Spreng RN, Setton R, Alter U, Cassidy BN, Darboh B, DuPre E, Kantarovich K, Lockrow AW, Mwilambwe-Tshilobo L, Luh W-M, Kundu P, Turner GR. Neurocognitive aging data release with behavioral, structural, and multi-echo functional MRI measures. OpenNeuro ds003592 v1.0.13, doi:10.18112/openneuro.ds003592.v1.0.13 |
| ds005003 (doi:10.18112/openneuro.ds005003.v2.0.0) | CC0-1.0 | none (public-domain dedication); cite the dataset | Leuthardt EC, Shimony JS, Snyder AZ, Dierker D, Park KY. Retrospective Task/Rest fMRI Data from Tumor Patients. OpenNeuro ds005003 v2.0.0, doi:10.18112/openneuro.ds005003.v2.0.0. The authors ask to cite doi:10.1016/j.nic.2017.06.011 and doi:10.1371/journal.pone.0236423 and to acknowledge accession ds005003. |
| ds004173 (doi:10.18112/openneuro.ds004173.v1.0.2) | CC0-1.0 | none (public-domain dedication); cite the dataset | Nárai Á, Hermann P, Auer T, Kemenczky P, Szalma J, Homolya I, Somogyi E, Vakli P, Weiss B, Vidnyánszky Z (2022). Movement-related artefacts (MR-ART) dataset of matched motion-corrupted and clean structural MRI brain scans. Scientific Data 9:630, doi:10.1038/s41597-022-01694-8. Dataset: OpenNeuro ds004173 v1.0.2, doi:10.18112/openneuro.ds004173.v1.0.2 |
| ds002603 (doi:10.18112/openneuro.ds002603.v1.0.0) | CC0-1.0 | none (public-domain dedication); cite the dataset | Snoek L, Beemsterboer T, Scholte HS. MB-EPI-comparison. OpenNeuro ds002603 v1.0.0, doi:10.18112/openneuro.ds002603.v1.0.0 |
| ds004884 (doi:10.18112/openneuro.ds004884.v1.0.2) | CC0-1.0 | none (public-domain dedication); cite the dataset | Gibson M, Newman-Norlund R, Bonilha L, Fridriksson J, Hickok G, Hillis AE, den Ouden DB, Rorden C (2024). The Aphasia Recovery Cohort, an open-source chronic stroke repository. Scientific Data 11:981. doi:10.1038/s41597-024-03819-7. Dataset: OpenNeuro ds004884 v1.0.2, doi:10.18112/openneuro.ds004884.v1.0.2 |
<!-- end: credits -->

## How it was chosen

The research survey (`tools/panel-survey/`: `sweep.py` over the latest snapshot of all 1,182 public
OpenNeuro MRI datasets, reading only directory listings and JSON sidecars; `probe.py`, `sidecar.py`,
`compact.py` and `analyze.py` for the candidates (in `research/`); the datasets' own MRIQC tables to rank motion and
quality without downloading images; `draft.py` for the catalog drafts) and the steps after the
approval (`assemble.py`, `tag_all.py`, `fetch_new.py`, the ds004884 survey `arc_*.py`, the ds004958
move `fsm_*.py`, `check_headers.py`, `deface_check.py`, `add_doi.py`, `sources_files.py`,
`panel_doc.py`) are described in [`tools/panel-survey/README.md`](../tools/panel-survey/README.md).
