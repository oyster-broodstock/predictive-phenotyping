# Oyster CAP: predictive phenotyping data

The shared, permanent home for the Oyster CAP project's data: resazurin metabolic assays, size measurements, tissue samples, physiology and ring trials from the five nodes (ARS, NOAA, TAMU, UW and VIMS), with the shared pipeline that checks, processes and summarizes them, and a place for everyone's own analyses.

> **MOCK DATA:** apart from `C1-VIMS-tumbledemo` (a real VIMS demo) and `C1-UW-rztemptest` (real 2025 UW test data), every experiment in `data/` is synthetic test data, and so are the results in `outputs/`. Mock rows carry `notes = MOCK DATA`.

**The documentation is five pages:**

| Page | For | What's in it |
|---|---|---|
| **This page** | Everyone | What's where, the rules on one page, who's who, results, using the data in R |
| 📘 **[Upload guide](docs/upload_guide.md)** | Anyone adding data | GitHub in plain English, the **resazurin experiment to-do list**, every upload click, error messages, fixing mistakes, names and IDs |
| 🔖 **[ID log](metadata/ID_LOG.md)** | Anyone needing a code | Every code in use (experiments, families, runs, reagent lots, samples), the next free one for each node, and each node's setup. Built automatically |
| 📊 **[Analysis guide](analyses/README.md)** | Anyone writing their own R code | Where your own analysis scripts go, the rules, how to start one from the template, which data tables to use |
| 🛠 **[Technical guide](docs/technical.md)** | Data managers, analysts, admins | How the resazurin pipeline and statistics work, how the data dictionary and validator rules are built, one-time repo settings |

---

## I want to…

| I want to… | Go here |
|---|---|
| **Upload data** (first time: start at section 1) | [Upload guide](docs/upload_guide.md) |
| **Run and upload a resazurin experiment** | [Upload guide §2: resazurin to-do list](docs/upload_guide.md#2-resazurin-experiment-to-do-list) |
| **Look up a code, or get a new one** | [ID log](metadata/ID_LOG.md) |
| **Start a new experiment** | [Upload guide §4, step 3](docs/upload_guide.md#step-3-new-experiment-register-it-same-branch) |
| **Understand an error from the automatic check** | [Upload guide §5](docs/upload_guide.md#5-reading-the-automatic-check) |
| **Fix data that are already merged** | [Upload guide §6](docs/upload_guide.md#6-adding-more-later-and-fixing-mistakes) |
| **Know what goes in each column** | [Data dictionary](metadata/data_dictionary.csv), [allowed values](metadata/vocab.csv), [templates](docs/templates/) |
| **See the results for an experiment** | [`outputs/data_reports/`](outputs/data_reports/): one report per experiment ([what's there](#results-outputs)) |
| **Analyse the data in R** | [Using the data in R](#using-the-data-in-r) below |
| **Write my own analysis script** for an experiment | [Analysis guide](analyses/README.md#make-a-new-analysis-step-by-step) |
| **Set up the repo (admins)** | [Technical guide §3](docs/technical.md#3-repo-setup-admins-one-time) |

---

## How to add data, in six steps

```
 1. Prepare        2. Branch            3. Upload               4. Pull request      5. Checks             6. Merge
 your files   →   your own copy    →   into raw/            →  "please review"  →  automatic check   →  data manager
                  of the repo                                                          + data report        approves
```

1. **Prepare** your files. For resazurin, four kinds: the **plate-reader files** (`<start date>_plate<n>_T<hours>`, e.g. `20271021_plate1_T0.txt`), a **plate metadata sheet** saying which oyster and treatment is in each well ([template](docs/templates/plate_metadata_TEMPLATE.csv)), a **size sheet** ([template](docs/templates/sizes_TEMPLATE.csv)) and a **temperature log** with 3-5 well temperatures per plate per timepoint ([template](docs/templates/temperature_TEMPLATE.csv)). Follow the [resazurin to-do list](docs/upload_guide.md#2-resazurin-experiment-to-do-list). Other data use the table [templates](docs/templates/). Your node's plate reader, usual operator, gear, site and oyster source are written once in [`metadata/nodes/<NODE>.csv`](metadata/nodes/), not in every sheet.
2. **Make a branch**, your own working copy, named `upload/<EXPERIMENT_ID>-<YYYYMMDD>`.
3. **Upload** into `data/<NODE>/<EXPERIMENT_ID>/raw/`. Every day of one experiment goes in the same `raw/`; a different experiment gets its own folder.
4. **Open a pull request**, fill in its checklist, and post the link in Slack.
5. **Wait for the checks.** *Validate data* tests every file. *Experiment reports* builds the run, read and size tables, analyses the curves, adds a data report and updates the ID log.
6. The **data manager reviews and merges.** Your data are now part of the official dataset.

---

## The rules on one page

| | Rule | Example |
|---|---|---|
| Experiment ID | `C{cycle}-{NODE}-{shortname}`, shortname in lowercase letters and numbers | `C1-UW-heatpriming` |
| Folders | `data/<NODE>/<EXPERIMENT_ID>/` with `README.md`, `raw/` (what you upload; no subfolders; never edited after merging) and `processed/` (made by code). One experiment = one folder, however many days it runs | `data/UW/C1-UW-heatpriming/raw/` |
| Resazurin files | `<YYYYMMDD>_plate<n>_T<hours>.<txt/csv/xlsx>` (date = day the plate was started), `plate_metadata_<EXPERIMENT_ID>.csv`, `sizes_<EXPERIMENT_ID>.csv`, `temperature_<EXPERIMENT_ID>.csv` (3-5 well temperatures per plate per timepoint) | `20271021_plate1_T0.txt` |
| Other tables | `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv` (date = day collected), in dictionary column order | `samples_C1-UW-heatpriming_20271021_v1.csv` |
| File types | CSV (UTF-8) for tables; plate-reader files and the two resazurin sheets may be `.xlsx`. Max 10 MB | |
| Empty cells | `NA` in tables (empty is fine in the resazurin sheets) | |
| Dates | `YYYY-MM-DD`; date-times ISO 8601 with offset (`2027-10-21T09:00:00-07:00`; sensors UTC `Z`) | `2027-10-21` |
| People | Initials, never full names | `ASH` |
| Node setup | Plate reader, usual operator, gear, site and oyster source: once per node in [`metadata/nodes/<NODE>.csv`](metadata/nodes/), one row per period from `valid_from`. A change = a new row, never an edit | `UW.csv` |
| Codes | Only experiments, families, tags and samples have codes; never reused. See the [ID log](metadata/ID_LOG.md). People, plate readers, gear and bags have none. Oysters in resazurin runs need no ID: each is identified by its plate and well, with its family in `family_id` | |
| Allowed values | Copied exactly from [`vocab.csv`](metadata/vocab.csv) | `CTRL`, not `control` |
| QC flags | `1` pass · `2` not checked · `3` suspect · `4` fail · `9` missing. 3 and 4 need a reason; required values may be `NA` only when flagged 4 or 9. Flag, never delete | |
| SOP deviations | Required for every run; `none` if none | |
| Bad plate-reader file | Keep it; add `EXCLUDED` to its name | `…_T0_EXCLUDED-read-twice.txt` |
| Corrections | Never edit a merged file; add a complete `_v2` beside it (highest version is used) | `…_v2.csv` |
| Access | Only *Shared* fields here: *Restricted* fields (storage locations, exact coordinates) stay `NA`; *Confidential* tables never appear | |
| Not on GitHub | Photos, PDFs, notebook scans, working spreadsheets, proprietary instrument files (Gen5 `.xpt`): on Drive, linked from the experiment README | |

`pipeline/validate.Rmd` checks these rules on every pull request.

---

## Map of the repository

```
predictive-phenotyping/
├── README.md                ← you are here
├── data/                    ← THE DATA: one folder per node (ARS, NOAA, TAMU, UW, VIMS, hub), then per experiment
│   └── UW/C1-UW-heatpriming/
│       ├── README.md           what the experiment is (from docs/templates/experiment_README.md)
│       ├── raw/                what was uploaded: plate-reader files + plate metadata sheet + size sheet + temperature log (+ other tables)
│       └── processed/          made by the pipeline: run, read, size and result tables; don't edit
├── metadata/                ← THE RULES AND THE REGISTRIES
│   ├── ID_LOG.md               every code in use + next free codes (built automatically)
│   ├── experiments.csv         registry of experiments   ← you add a row for a new experiment
│   ├── nodes/<NODE>.csv        each node's setup: plate reader, operator, gear, site, oyster source   ← each node
│   ├── data_dictionary.csv     every column of every table: meaning, unit, format, required?
│   ├── vocab.csv               allowed values for categorical columns
│   ├── tables.csv              all 24 tables: one row means what, key, who submits, where it lives
│   ├── id_scheme.csv, conventions.csv, open_questions.csv   copied from the dictionary workbook
│   └── dictionary_amendments.csv, DICTIONARY_VERSION        see the technical guide
├── outputs/                 ← PIPELINE RESULTS YOU CAN READ WITHOUT RUNNING CODE (rewritten on every run)
│   ├── data_reports/<NODE>/<EXPERIMENT_ID>/   dated summary reports
│   └── analysis/<NODE>/<EXPERIMENT_ID>/       current tables and figures (your own analyses go in analyses/, not here)
├── docs/
│   ├── upload_guide.md         everything for uploaders
│   ├── technical.md            pipeline, dictionary, admin settings
│   └── templates/              plate metadata, size sheet and temperature log templates, table templates, experiment README
├── analyses/                ← YOUR OWN ANALYSES (anyone): scripts + their results, read-only on the data
│   ├── README.md               the analysis guide
│   ├── _template/              analysis_TEMPLATE.Rmd: copy this to start
│   ├── <NODE>/<EXPERIMENT_ID>/ one experiment's extra analyses
│   └── project/<topic>/        analyses across experiments
├── pipeline/                ← THE SHARED PIPELINE (data manager): checks, processing, reports for every experiment
│   ├── validate.Rmd, experiment_report.Rmd, id_log.Rmd, oystercap.Rmd
│   ├── resazurin/              build, normalize, features, analyze, predict + tests
│   └── tools/                  data dictionary builder
└── .github/                 ← the automatic checks, the report workflow, the pull request form
```

### The tables

| Table | Where | One row per | Links to |
|---|---|---|---|
| `resazurin_runs` | processed (built from the plate metadata sheet) | assay run: protocol, reagent lot, plate reader, settings, operator, gear, site, oyster source (from the node file), **sop_deviations** | `experiments` |
| `resazurin_reads` | processed (built from the plate-reader files) | plate × well × timepoint | `resazurin_runs`, `measurements` |
| `measurements` | processed (built from the size sheet; an untagged oyster's ID is its plate and well); raw when measured without a resazurin run | animal × date | |
| `samples` | raw | tissue sample | |
| `physiology` | raw | sample × assay | `samples` |
| `ring_trials` | raw (hub) | blind-coded animal × node | `resazurin_runs` |
| `resazurin_summary` | processed | animal × run: AUC, max fold change | `resazurin_runs` |
| `resazurin_metabolism` | processed | sample well × timepoint: fold change, blank correction, metabolism | `resazurin_runs` |
| `resazurin_curve_features` | processed | animal × run × curve: peak, vmax, depression, trajectory … | `resazurin_runs` |

All 24 dictionary tables (sites, broodstock, families, deployment units, field survival, challenge trials, environmental time series, qPCR …) are listed in [`metadata/tables.csv`](metadata/tables.csv), with where each belongs.

### Results (outputs)

- **`outputs/data_reports/<NODE>/<EXPERIMENT_ID>/`** keeps **every** dated report (`data_report_<EXP>_<YYYYMMDD>.md`, with its figures in `…_files/`), so you can see what the data looked like on any date. Its `README.md` lists them, newest first. A second run on the same day replaces that day's report.
- **`outputs/analysis/<NODE>/<EXPERIMENT_ID>/`** always shows the **current** data: `tables/` (runs, per-animal data, AUC by group, ANOVA, pairwise tests, curve features, trajectory classes, QC flags) and `figures/` (raw fluorescence per run date, well temperatures over time against their targets, curves, AUC by group and plate). Replaced on every run.
- **`outputs/analysis/project/resazurin/`**: family statistics and phenotype prediction across experiments.
- All are updated by the *Experiment reports* workflow on pull requests that add data, or by knitting `pipeline/experiment_report.Rmd`. `outputs/html/` (knitted notebooks) isn't committed.

---

## Where things live: GitHub, Drive, Slack

**One source of truth per file:** a CSV lives on GitHub only; a photo archive lives on Drive and is *linked* from the experiment README. Two copies always drift apart.

| | **GitHub** (this repo) | **Google Drive** | **Slack** |
|---|---|---|---|
| Purpose | The permanent, versioned, citable record | Working files and anything that isn't tidy tabular data | Coordination only |
| Holds | Data tables, plate-reader files and resazurin sheets (metadata, sizes, temperatures), registries, code, finalized SOPs and guides | Large or proprietary instrument files (Gen5 `.xpt`, > 10 MB), images, notebook scans, working `.xlsx`, draft SOPs, manuscripts, meeting notes, grant documents, the **restricted** roster and sample logs | PR links, questions, announcements |
| Changed by | Pull request, reviewed by the data manager | Normal editing | n/a |
| Never | Images, PDFs, working spreadsheets, names, storage locations, exact coordinates | The authoritative copy of any CSV | Data files |

```
Oyster CAP/  (Google Drive)
  01_admin/                     grant, budgets, reports, contacts
  02_protocols/                 draft SOPs (final versions go to GitHub)
  03_supporting_data/<NODE>/<EXPERIMENT_ID>/    same IDs as GitHub
      instrument_exports/       proprietary or very large instrument files only
      images/  notebook_scans/
  04_restricted/                roster of people (initials → names), sample storage logs, site coordinates
  05_analysis_drafts/  06_manuscripts/  07_meetings/
```

The experiment ID ties everything together: GitHub folder, Drive folder, file names, pull request title and Slack message.

**Principles:** the experiment is the unit (one folder, one README, one Drive folder) · tidy tables from the data dictionary, so every node's data combine with one `load_table()` call · raw is write-once, processed is reproduced by versioned code · flag, don't delete · deviations are data · stable codes, not names · controlled vocabulary · automatic checks, human review.

---

## Who's who

| Node / role | Contact | Experiments |
|---|---|---|
| ARS | Louis Plough / Sam Gurr (OSU) | [ID log](metadata/ID_LOG.md#experiments) |
| NOAA | Mac Gavery (R&D lead; interim Standardization Coordinator) | 〃 |
| TAMU | Hollenbeck | 〃 |
| UW | Steven Roberts (PD; data hub) | 〃 |
| VIMS | Hamish Small / Walton | 〃 |
| hub (cross-node ring trials, inter-calibration) | Standardization Coordinator (interim: Gavery) | 〃 |

- **Uploaders (each node):** prepare files, open the pull request, fix anything flagged.
- **Lead data manager:** owns `metadata/`, reviews and merges pull requests, maintains the validator, gives repo access.
- **Standardization Coordinator:** ring trials and SOP versions (`data/hub/`), site codes.
- **Node leads:** approve their node's submissions (via CODEOWNERS, when configured).

**Help:** ask in the project Slack channel, with your pull request link. Something in a guide unclear? Say so there, so it can be fixed for everyone.

---

## Using the data in R

You don't need R to upload data. To analyse it:

1. Clone the repo (GitHub Desktop → **File → Clone repository** → `predictive-phenotyping`).
2. In RStudio, once: `install.packages(c("rmarkdown", "readxl"))`.
3. Load any table, across every node and experiment:

```r
setwd("~/Documents/GitHub/predictive-phenotyping")          # wherever you cloned it
source(knitr::purl("pipeline/oystercap.Rmd", output = tempfile(), quiet = TRUE))
reads <- load_table("resazurin_reads")                       # every node, newest versions, typed columns
summ  <- load_table("resazurin_summary", nodes = c("UW", "NOAA"))
```

| Notebook (open in RStudio, click **Knit**) | What it does |
|---|---|
| `pipeline/validate.Rmd` | The same checks as the pull request, on your copy |
| `pipeline/experiment_report.Rmd` | Remakes an experiment's data report (**Knit with Parameters…** → experiment ID) |
| `pipeline/id_log.Rmd` | Rebuilds `metadata/ID_LOG.md` |
| `pipeline/resazurin/process.Rmd` | Builds the run/read/size tables from the uploads (`build.Rmd`), then normalization, AUC and curve features |
| `pipeline/resazurin/analyze.Rmd` | Family statistics and phenotype prediction across experiments |

How they work: [technical guide](docs/technical.md).

**Your own analyses** go in `analyses/`, not in `pipeline/`. `pipeline/` is the shared code that runs on every experiment, so only the data manager changes it. To start a script for one experiment, copy `analyses/_template/analysis_TEMPLATE.Rmd` into `analyses/<NODE>/<EXPERIMENT_ID>/`; the [analysis guide](analyses/README.md) walks through it step by step.
