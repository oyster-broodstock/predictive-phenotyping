# Oyster CAP: predictive phenotyping data

The shared home for the Oyster CAP project's resazurin metabolic assays and related data from the five nodes (ARS, NOAA, TAMU, UW and VIMS), with the shared code that checks and analyses them.

> **MOCK DATA:** apart from `C1-VIMS-tumbledemo` (a real VIMS demo) and `C1-UW-rztemptest` (real 2025 UW test data), every experiment in `data/` is synthetic test data, and so are the results in `outputs/`.

---

## Running a resazurin assay: four steps

Follow the **Resazurin SOP** (v0.1 draft, 29 Oct 2026; on the project Drive in `02_protocols/`). This repo gives you a checklist, a sheet to print, a datasheet to fill in, and the upload steps.

| | Step | Use |
|---|---|---|
| **1** | **Prepare**: plan the run, make the reagents, set up the reader and incubator, download the templates | 📋 [Assay preparation checklist](docs/assay_preparation.md) |
| **2** | **Run the assay** and write everything down at the bench | 🖨 [Field sheet (2-page PDF to print)](docs/resazurin_field_sheet.pdf) |
| **3** | **Record**: export the plate-reader files with the SOP names and type the field sheet into the datasheet | 📊 [Datasheet template (Excel)](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/templates/datasheet_TEMPLATE.xlsx) |
| **4** | **Upload** the files on GitHub; a robot checks them and comments on anything to fix | 📘 [Upload guide](docs/upload_guide.md) |

```
 1. Prepare  →  2. Run the assay  →  3. Plate-reader files     →  4. Upload to a branch  →  Robot comments  →  Data manager
   checklist      field sheet           + datasheet.xlsx              (pull request)            ✅ / ❌           merges
```

What you upload for each experiment is just **two things**, in `data/<NODE>/<EXPERIMENT_ID>/raw/`:

- the **plate-reader files**, one per plate per read, named `<start date>_<Site>_<Stage>_<Temp>_P<##>_T<hours>.xlsx` (e.g. `20261111_VIMS_juv_36C_P03_T1.5.xlsx`);
- the **datasheet**, `datasheet_<EXPERIMENT_ID>.xlsx`, with five tabs from the SOP's run worksheet: **Runs**, **Wells** (plate map), **Sizes** (shell area), **Temperatures** and **Survival**.

The pipeline does the rest: it builds the standard tables, corrects for blanks and normalizes by shell area as in SOP §13, checks the linear phase, and writes a data report with figures.

---

## I want to…

| I want to… | Go here |
|---|---|
| **Get ready for a run** | [Assay preparation](docs/assay_preparation.md) |
| **Upload a run** (first time: start at section 1) | [Upload guide](docs/upload_guide.md) |
| **Fix a problem the robot found** | [Upload guide §5](docs/upload_guide.md#5-if-the-check-finds-a-problem) |
| **Add another day, or correct merged data** | [Upload guide §6](docs/upload_guide.md#6-adding-more-later-and-fixing-mistakes) |
| **Find a code (experiment, family, run) or get a new one** | [ID log](metadata/ID_LOG.md) |
| **See the results for an experiment** | [`outputs/data_reports/`](outputs/data_reports/): one report per experiment, with figures |
| **Analyse the data in R** | [Using the data in R](#using-the-data-in-r) below, and the [analysis guide](analyses/README.md) |
| **Know exactly what each column means** | [Data dictionary](metadata/data_dictionary.csv) and [allowed values](metadata/vocab.csv) |
| **Understand how the pipeline, rules and folders work** | [Technical guide](docs/technical.md) (data managers and analysts) |

---

## Where things live

| | **GitHub** (this repo) | **Google Drive** | **Slack** |
|---|---|---|---|
| For | The permanent, checked record | Working files and anything that isn't a table | Coordination |
| Holds | Plate-reader files, datasheets, data tables, code, guides | Photos, ImageJ outlines, notebook scans, randomization files, draft SOPs, large or proprietary instrument files (Gen5 `.xpt`) | Pull request links, questions |

The **experiment ID** (e.g. `C1-VIMS-heatpriming`) ties everything together: the GitHub folder, the Drive folder (`Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`), the file names and the pull request.

## Who's who

| Node / role | Contact |
|---|---|
| ARS | Louis Plough / Sam Gurr (OSU) |
| NOAA | Mac Gavery (R&D lead; interim Standardization Coordinator) |
| TAMU | Hollenbeck |
| UW | Steven Roberts (PD; data hub) |
| VIMS | Hamish Small / Walton |
| hub (ring trials, inter-calibration) | Standardization Coordinator (interim: Gavery) |

- **Uploaders** (each node): run the assay, upload, fix anything the robot flags.
- **Site assay lead** (each node): signs off each run (`signed_off_by` on the datasheet).
- **Lead data manager**: reviews and merges pull requests, looks after `metadata/` and the pipeline, gives repo access.

**Help:** ask in the project Slack channel, with your pull request link.

---

## Using the data in R

You don't need R to upload data. To analyse it, clone the repo (GitHub Desktop → **File → Clone repository**), run `install.packages(c("rmarkdown", "readxl"))` once, then:

```r
setwd("~/Documents/GitHub/predictive-phenotyping")          # wherever you cloned it
source(knitr::purl("pipeline/oystercap.Rmd", output = tempfile(), quiet = TRUE))
summ <- load_table("resazurin_summary")                      # every node, newest versions, typed columns
runs <- load_table("resazurin_runs", nodes = c("UW", "VIMS"))
```

Your own scripts go in `analyses/` (start from `analyses/_template/analysis_TEMPLATE.Rmd`; see the [analysis guide](analyses/README.md)). The shared pipeline in `pipeline/` is changed only by the data manager. How it all works, the full folder map and the rules the robot checks: [technical guide](docs/technical.md).
