# Oyster CAP: predictive phenotyping data

This repository is the shared, permanent home for the Oyster CAP project's data. It holds resazurin metabolic assays, size measurements, tissue samples, physiology and ring trials from the five nodes (ARS, NOAA, TAMU, UW and VIMS), along with the code that checks, processes and summarizes them.

> **New to GitHub?** You don't need to know Git or install anything to upload data. Start with **[GitHub in plain English](docs/github_basics.md)** (10 minutes), then follow the **[upload guide](docs/upload_guide.md)**.

> **Mock data:** apart from `C1-VIMS-tumbledemo`, every experiment in `data/` is synthetic test data.

---

## I want to…

| I want to… | Go here |
|---|---|
| **Upload data for the first time** | 1. [GitHub in plain English](docs/github_basics.md) → 2. [Upload guide](docs/upload_guide.md) |
| **Know what to name a file, folder or ID** | [Naming and metadata guide](docs/naming_and_metadata.md) |
| **Start a new experiment** | [Naming and metadata guide: a new experiment](docs/naming_and_metadata.md#5-starting-a-new-experiment) |
| **Know what goes in each column** | [Data dictionary](metadata/data_dictionary.csv) and [allowed values](metadata/vocab.csv), or start from a [template](docs/templates/) |
| **Upload resazurin plate-reader files** | [Upload guide: resazurin runs](docs/upload_guide.md#resazurin-runs) |
| **See the results for an experiment** | [`outputs/data_reports/`](outputs/README.md): one report per experiment, no code needed |
| **Fix data that are already merged** | [Upload guide: fixing merged data](docs/upload_guide.md#fixing-data-that-are-already-merged) |
| **Understand an error from the automatic check** | [Upload guide: reading the check](docs/upload_guide.md#step-6-read-the-automatic-check) |
| **Analyse the data in R** | [Using the data](#using-the-data-in-r) below, and the [resazurin pipeline](docs/resazurin_pipeline.md) |
| **Know what goes on GitHub, Drive or Slack** | [Data management plan](docs/data_management.md) |
| **Set up the repo (admins only)** | [Repo setup](docs/repo_setup.md) |

---

## How to add data, in six steps

```
 1. Prepare        2. Branch            3. Upload               4. Pull request      5. Checks             6. Merge
 your files   →   your own copy    →   into a dated folder  →  "please review"  →  automatic check   →  data manager
 (templates)      of the repo                                                          + data report        approves
```

1. **Prepare** your files from the [templates](docs/templates/). Save tables as **CSV**, write `NA` in empty cells, and name them by the [naming rules](docs/naming_and_metadata.md).
2. **Make a branch**, your own copy of the repo to work in, named `upload/<EXPERIMENT_ID>-<YYYYMMDD>`.
3. **Upload** your files into `data/<NODE>/<EXPERIMENT_ID>/raw/<YYYYMMDD>/`, one folder for each day of data.
4. **Open a pull request** and fill in the checklist. Post its link in Slack.
5. **Wait for the checks.** **Validate data** tests every file against the data dictionary. **Experiment reports** adds a data report you can read.
6. The **data manager reviews and merges.** Your data are now part of the official dataset.

The **[upload guide](docs/upload_guide.md)** walks through every click, on the GitHub website or in GitHub Desktop.

---

## The rules on one page

| | Rule | Example |
|---|---|---|
| Experiment ID | `C{cycle}-{NODE}-{shortname}`, with the shortname in lowercase letters and numbers only | `C1-UW-heatpriming` |
| Experiment folder | `data/<NODE>/<EXPERIMENT_ID>/` | `data/UW/C1-UW-heatpriming/` |
| Raw data folder | `raw/<YYYYMMDD>/`, one per day (the day the plates were read or samples taken) | `raw/20271021/` |
| File name | `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, where the date is the folder's date | `measurements_C1-UW-heatpriming_20271021_v1.csv` |
| Branch name | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` | `upload/C1-UW-heatpriming-20271021` |
| File type | CSV (UTF-8) for tables. Plate-reader exports may stay `.xlsx`, `.txt` or `.csv`. | |
| Empty cells | Write `NA`. Never leave a cell blank. | |
| Dates | `YYYY-MM-DD` | `2027-10-21` |
| People | Operator IDs, never names | `UW-OP04` |
| Allowed values | Copy them exactly from [`metadata/vocab.csv`](metadata/vocab.csv) | `CTRL`, not `control` |
| QC flags | `1` pass · `2` not checked · `3` suspect · `4` fail · `9` missing. Flags 3 and 4 need a reason in `notes`. | |
| SOP deviations | Required for every run. Write `none` if there were none. | |
| Corrections | Never edit a merged file. Add a complete new version, `_v2`, beside it. | `..._v2.csv` |
| Not on GitHub | Photos, PDFs, notebook scans, people's names, exact site coordinates. These go on Drive. | |

---

## Map of the repository

```
predictive-phenotyping/
│
├── README.md                ← you are here
│
├── data/                    ← THE DATA. One folder per node, then one per experiment
│   ├── README.md               table list and rules
│   ├── UW/  VIMS/  TAMU/  ARS/  NOAA/  hub/
│   │   └── C1-UW-heatpriming/          one experiment
│   │       ├── README.md               what the experiment is (from the template)
│   │       ├── design_C1-UW-heatpriming.csv   optional: which group each animal is in
│   │       ├── raw/                    data exactly as collected; never edited after merging
│   │       │   ├── 20271021/           one folder per day: CSV tables + plate-reader exports + plate layout
│   │       │   └── 20271104/
│   │       └── processed/              made by code; don't edit
│
├── metadata/                ← THE RULES AND THE REGISTRIES
│   ├── data_dictionary.csv     every column of every table: meaning, units, format, required?
│   ├── vocab.csv               allowed values for categorical columns
│   ├── tables.csv              every table and where it belongs
│   ├── id_scheme.csv           how IDs are built
│   ├── experiments.csv         registry: every experiment ID   ← you add a row for a new experiment
│   ├── units.csv               registry: gear units → family, site, treatment
│   ├── operators.csv           registry: people's IDs (names are kept privately on Drive)
│   └── instruments.csv         registry: plate readers and sensors
│
├── outputs/                 ← RESULTS YOU CAN READ WITHOUT RUNNING CODE
│   ├── data_reports/<NODE>/<EXPERIMENT_ID>/   dated summary report for each experiment
│   └── analysis/<NODE>/<EXPERIMENT_ID>/       current tables and figures
│
├── docs/                    ← GUIDES
│   ├── github_basics.md        GitHub in plain English (start here)
│   ├── upload_guide.md         step-by-step upload, website or GitHub Desktop
│   ├── naming_and_metadata.md  every naming rule and what metadata to add
│   ├── resazurin_pipeline.md   how the resazurin analysis works
│   ├── data_management.md      what goes on GitHub, Drive and Slack, and why
│   ├── repo_setup.md           one-time settings for admins
│   └── templates/              blank CSV templates for every table + experiment README
│
├── code/                    ← R MARKDOWN NOTEBOOKS (you don't need these to upload)
│   ├── validate.Rmd            the automatic check, which you can also run yourself
│   ├── experiment_report.Rmd   makes the data reports in outputs/
│   ├── oystercap.Rmd           loads any table across all nodes
│   └── resazurin/              plate-reader import, processing, analysis, tests
│
└── .github/                 ← automation: the checks, the report workflow, the pull request form
```

---

## Reference: formats, dictionaries and standards

| Resource | What it tells you |
|---|---|
| [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) | Every field in every table: description, type, unit, format, whether it's required, the ID pattern and the allowed range |
| [`metadata/vocab.csv`](metadata/vocab.csv) | The allowed values for each categorical field (node, tissue, treatment, qc_flag …) |
| [`metadata/tables.csv`](metadata/tables.csv) | All 24 tables: one row means what, primary key, who submits it, and where it lives |
| [`metadata/id_scheme.csv`](metadata/id_scheme.csv) | How every ID is built (site, family, unit, animal, sample, run, operator, instrument) |
| [`metadata/conventions.csv`](metadata/conventions.csv) | File format, field-name, date and datetime conventions |
| [`metadata/README.md`](metadata/README.md) | How the dictionary is built from the EC-reviewed workbook, and the changes proposed here |
| [`docs/templates/`](docs/templates/) | A blank CSV for each table, with the columns in the right order |
| [`data/README.md`](data/README.md) | The tables in this repo and the data rules |
| [`docs/resazurin_pipeline.md`](docs/resazurin_pipeline.md) | Plate formats, the layout file, the calculations and the statistics |
| [`outputs/README.md`](outputs/README.md) | What's in the analysis and data report folders |

---

## Using the data in R

You don't need R to upload data. To analyse it:

1. Get a copy of the repo on your computer: GitHub Desktop → **File → Clone repository** → `predictive-phenotyping`.
2. Open RStudio and install the two packages once: `install.packages(c("rmarkdown", "readxl"))`.
3. Load any table, across every node and experiment:

```r
setwd("~/Documents/GitHub/predictive-phenotyping")          # wherever you cloned it
source(knitr::purl("code/oystercap.Rmd", output = tempfile(), quiet = TRUE))
reads <- load_table("resazurin_reads")     # every node, newest file versions, columns typed
runs  <- load_table("resazurin_runs", nodes = "VIMS")
```

| Notebook (open in RStudio, click **Knit**) | What it does |
|---|---|
| `code/validate.Rmd` | Runs the same checks as the pull request, on your own copy |
| `code/experiment_report.Rmd` | Remakes an experiment's data report (**Knit with Parameters…** → experiment ID) |
| `code/resazurin/ingest.Rmd` | Turns plate-reader exports + a layout into the standard tables |
| `code/resazurin/process.Rmd` | Normalization, AUC and curve features |
| `code/resazurin/analyze.Rmd` | Family statistics and phenotype prediction across experiments |

---

## Getting help

- **Questions:** ask in the project Slack channel. Include the link to your pull request if you have one.
- **Access to the repo:** send your GitHub username to the lead data manager.
- **Your operator ID, a new unit ID or a new instrument ID:** ask the data manager or the Coordinator.
- **Something in a guide is unclear:** say so in Slack, so the guide can be fixed for everyone.

Related places: **Google Drive** (`Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`) for photos, notebook scans and large or proprietary instrument files. **Slack** for coordination only; no data live there.
