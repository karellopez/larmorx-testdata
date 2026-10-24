# The data panel's survey and checks

The scripts that chose the [data panel](../../docs/panel.md) (2026-10-24), built its catalog entries
and checked its files, kept so that every step can be re-run. They read OpenNeuro's public GraphQL API
(`https://openneuro.org/crn/graphql`) and download only what each says; nothing downloaded is ever
executed. Python 3.12 standard library, plus nibabel, numpy, scipy and matplotlib where noted.

## 1. The survey (the research agent's proposal): `research/`

Kept as they ran (so `ruff` skips this folder), from a working directory with `scripts/` (these
files) and `meta/` (their outputs) side by side: `ROOT` is the parent of the script's folder, and
`draft.py` names the catalog's path on the machine it ran on. To re-run, copy them into such a
layout. `panel-spec.json` is the panel's specification as proposed (with sub-fsm02cd for ds004958).

| Script | What it does |
|---|---|
| `sweep.py [workers]` | the latest snapshot of every public OpenNeuro MRI dataset: the first subject's listing and one BOLD/T1w sidecar each → `meta/sweep.jsonl` (resumable) |
| `analyze.py meta/sweep.jsonl` | the sweep's summaries per criterion (field strength, vendor, multiband, …) |
| `probe.py info/ls/tree/get …` | a dataset's snapshot, description and summary; listings; small text files (≤ 3 MB, JSON/TSV/text only) |
| `sidecar.py file.json …` | the acquisition fields of BIDS sidecars, and the slice order from `SliceTiming` |
| `compact.py meta/<ds>` | one line per sidecar of a probed dataset, with the image sizes |
| `linkcheck.py ds …` | whether a dataset's field maps carry `IntendedFor` or `B0FieldIdentifier` |
| `show.py result.json` | a search result of the GraphQL API, one line per dataset |
| `gql.sh '<query>'` | one GraphQL query (curl) |
| `sagittal.py out.png file …` | a quick para-sagittal view, for a first defacing look (never published) |
| `draft.py panel-spec.json out/` | the draft catalog files from `panel-spec.json` (the panel's specification, kept here): sizes and pinned URLs from the snapshots, JSON/TSV fetched and hashed, images without a hash |

## 2. After the approval: the catalog

Run from the repository's root (`PYTHONPATH=src` or an editable install).

| Script | What it does |
|---|---|
| `assemble.py <drafts> catalog` | the drafts into `catalog/`: new collections copied, additions appended, existing files tagged `panel` |
| `tag_all.py catalog/<c>.toml …` | the tag `panel` on every entry of the given collections (sidecars and descriptions too: the panel is a complete BIDS subset) |
| `fetch_new.py [--jobs 3] catalog/<c>.toml …` | every `panel` entry: downloaded where it has no SHA-256 (into the downloader's cache), hashed, the hash written into the TOML, and every file checked against the snapshot's own content key (git-annex `MD5E` key or git blob id) |
| `arc_lesions.py out [--headers]` | ds004884: every lesion mask, its session's files, and (`--headers`) the grids of the candidate sessions' T1w, mask and reference image (range requests of 64 KiB) |
| `arc_volumes.py out` | ds004884: the lesion volume of every candidate (the masks only, about 20 KB each) |
| `arc_fetch.py out dest sub/ses …` | ds004884: the T1w, T2w and mask of chosen sessions |
| `arc_align.sh data out sub/ses …` | ds004884: a rigid ANTs registration of each session's T2w to its T1w, from their headers (ANTs 2.6.5, 3 threads) |
| `arc_motion.py align` | the residual motion those registrations find (rotation, translation, largest displacement over a brain-sized box) |
| `arc_collection.py catalog` | `catalog/openneuro-ds004884.toml` (sub-M2079 ses-217) |
| `fsm_bold.py` | ds004958: every subject's rest BOLD, its size and what its header promises (finds the truncated sub-fsm02cd run) |
| `fsm_collection.py catalog/openneuro-ds004958.toml` | ds004958 moved from sub-fsm02cd to sub-fsm64ps |
| `add_doi.py catalog/<c>.toml …` | each collection's `doi`, from its `DatasetDOI` |

## 3. The checks after the fetch

| Script | What it does |
|---|---|
| `check_headers.py out` | every panel image's header and every sidecar's acquisition fields, and every image read to its end against its header's size → `out/headers.json` |
| `deface_check.py out [--dataset ds…] [--closeup path [--noise]]` | the defacing sheets (mid- and para-sagittal slices, surfaces from the front and the side at a low threshold), one per dataset, or a close-up; `--noise` draws sagittal slices across the face where MP2RAGE's noisy background defeats a surface. **Private output**: never commit or publish it |
| `reindex.py` | `catalog/index.json` for the current files, keeping every unchanged file's entry |
| `sources_files.py <collection> [--write]` | the "Files" section of a sources page |
| `panel_doc.py [--check]` | the generated tables of `docs/panel.md` (the test suite runs `--check`) |
