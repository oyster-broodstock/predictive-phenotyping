# Technical guide

For data managers, analysts and repo admins: how the resazurin pipeline works, how the data dictionary and validator rules are built, and the one-time GitHub settings. **Uploaders don't need this page**; they use the [upload guide](upload_guide.md).

[← Back to the main page](../README.md)

**Contents:** [1. Resazurin pipeline](#1-resazurin-pipeline) · [2. Data dictionary and validator rules](#2-data-dictionary-and-validator-rules) · [3. Repo setup (admins, one time)](#3-repo-setup-admins-one-time)

---

## 1. Resazurin pipeline

This pipeline takes plate-reader exports and turns them into curve characteristics and family phenotype predictions. It is written as R Markdown notebooks and is a base-R port of the RobertsLab analysis in [`sormi-assay-development/Resazurin/code`](https://github.com/RobertsLab/sormi-assay-development/tree/main/Resazurin/code) (Huffmyer et al. 2025, *From Blue to Pink*). It reproduces that analysis exactly (see [Verification](#15-verification)).

```
data/<NODE>/<EXP>/raw/   what people upload, all days of the experiment together (no subfolders):
        │                 <start date>_plate<n>_T<hours>.txt  +  plate_metadata_<EXP>.csv  +  sizes_<EXP>.csv
        │  pipeline/validate.Rmd              checks the upload (also runs on every pull request)
        │  pipeline/resazurin/process.Rmd
        │     1. build.Rmd                exports + sheets -> runs, reads, measurements (autodetect plate format, times, ex/em, gain)
        │     2. normalize -> AUC -> curve features                                   (sormi 01.00 + 03.5)
        ▼
data/<NODE>/<EXP>/processed/resazurin_runs_*, resazurin_reads_*, measurements_*,
                            resazurin_summary_*, resazurin_metabolism_*, resazurin_curve_features_*
        ├─ pipeline/experiment_report.Rmd   per experiment: statistics tables, figures, dated data report
        │     ▼
        │  outputs/analysis/<NODE>/<EXP>/            tables/, figures/ (incl. raw-fluorescence QC per run date)
        │  outputs/data_reports/<NODE>/<EXP>/        data_report_<EXP>_<YYYYMMDD>.md
        │
        └─ pipeline/resazurin/analyze.Rmd     across experiments: family statistics + phenotype prediction (sormi 03.5 + 04)
              ▼
           outputs/analysis/project/resazurin/curve_features/, .../phenotype_prediction/
```

Everything in `outputs/` except `outputs/html/` (knitted notebooks) is committed, so the results can be read on GitHub without running any code.

**`pipeline/` vs `analyses/`.** `pipeline/` holds only the shared code that runs on every experiment; change it only through a reviewed pull request, because it changes everyone's results. Its notebooks find the repo root by looking for `metadata/data_dictionary.csv` (or `$OYSTERCAP_ROOT`), so the folder name doesn't appear in any logic beyond the `source_rmd(file.path(root, "pipeline", ...))` calls and the workflow paths. One-off and exploratory work goes in `analyses/<NODE>/<EXPERIMENT_ID>/` or `analyses/project/<topic>/`, starting from `analyses/_template/analysis_TEMPLATE.Rmd`. Those scripts only read `data/`, `metadata/` and `outputs/analysis/`, and they write to their own `output/` folder ([analysis guide](../analyses/README.md)). The validator doesn't check `analyses/`, and the report workflow doesn't run for pull requests that change only `analyses/`.

### 1.0 How the notebooks are organized

**Workflows** take parameters and write an HTML report. In RStudio, open the notebook, click the arrow next to **Knit**, and choose **Knit with Parameters…**. From the command line, run `rmarkdown::render()` with `params = list(...)`; relative paths are resolved against the repo folder.

| Notebook | Role |
|---|---|
| `process.Rmd` | Upload files → built tables → processed results |
| `analyze.Rmd` | Families and prediction |
| `../experiment_report.Rmd` | Per-experiment tables, figures and data report |
| `../id_log.Rmd` | Rebuilds `metadata/ID_LOG.md` (every code in use, next free codes) |
| `../validate.Rmd` | Data validation |

**Function libraries** are loaded by the workflows with `source_rmd()`, which runs a notebook's R chunks and skips demo chunks marked `purl = FALSE`. Knit a library on its own to read its documentation and see a small example.

| Notebook | Port of |
|---|---|
| `plate_reader.Rmd` | — (reads any plate-reader export) |
| `layout.Rmd` | — (joins wells to exports) |
| `build.Rmd` | — (reads the plate metadata, size and temperature sheets, checks an experiment's raw folder, builds runs/reads/measurements) |
| `normalize.Rmd` | sormi `01.00` |
| `features.Rmd` | sormi `03.5` |
| `predict.Rmd` | sormi `04` |
| `../oystercap.Rmd` | Shared helpers |

**Requirements.** Knitting needs R (≥ 4.1) and the `rmarkdown` package; RStudio includes pandoc. The code itself uses only base R. Reading `.xlsx` exports also needs the `readxl` package. Reports go to `outputs/html/` when rendered from the command line as shown below (`outputs/html/` is not committed).

### 1.1 Build: upload files → runs, reads and measurements

People upload four kinds of files into the experiment's `data/<NODE>/<EXP>/raw/` folder, all days together (see the [upload guide](upload_guide.md#2-resazurin-experiment-to-do-list)):

| File | Name | Holds |
|---|---|---|
| Plate-reader exports | `<YYYYMMDD>_plate<n>_T<hours>.<txt/csv/xlsx>`, date = the day the plate was started (also on a next-day `T24`) | One plate at one timepoint |
| Plate metadata sheet(s) | `plate_metadata_<EXP>.csv` or `.xlsx` (several sheets starting `plate_metadata` are combined) | One row per used well: `date` (plate start date), `plate`, `well`, `well_type`, `family_id`, optional `unit_id` (free-text bag label)/`animal_id`, `temperature_c`, optional `exclude`/`exclude_reason`, run details (`reagent_lot`, `resazurin_ug_ml`, `antibiotic`, `volume_ul`, `protocol_version`, `sop_deviations`, optional `run_qc_flag`/`run_notes`), optional overrides of the node file (`operator`, `plate_reader`, `plate_reader_serial`, `gain`, `gear_type`, `site`, `oyster_source`), and any extra columns as treatment groups |
| Node metadata file (in `metadata/`, not `raw/`) | `metadata/nodes/<NODE>.csv` | One row per period of a node's setup: `node`, `valid_from` (YYYY-MM-DD), `operator` (initials), `plate_reader` (required), `plate_reader_serial`, `gain`, `gear_type`, `site`, `oyster_source`, `notes` |
| Temperature log(s) | `temperature_<EXP>.csv` or `.xlsx` (several are combined) | One row per reading: `experiment_id`, `date`, `plate`, `timepoint_h`, `well`, `temperature_c` (+ optional `read_time`, `instrument_id`, `operator_id`, `notes`); 3-5 wells per plate per timepoint. Read by `experiment_temperatures()` for the report; not a dictionary table |
| Size sheet(s) | `sizes_<EXP>.csv` or `.xlsx` (several are combined) | One row per oyster well: `date`, `plate`, `well`, `shell_length_mm` (+ optional width, depth, weight, notes) |

`build.Rmd` (run by `process.Rmd` for every experiment with plate metadata sheets) combines the sheets, then, for each plate start date:

1. **Matches files to plates.** A plate is its start date (the 8 digits at the front of the export name) plus its label, so a label can be reused on another date. The timepoint is the `T<hours>` at the end of the export name; the plate label is the part of the name starting with `plate` (`20250610_21C_plate1_T0.txt` → plate `1`), or else the part between the date and the timepoint (`20260624_round1_T3.txt` → `round1`). Labels in the sheet are matched the same way, so `plate1`, `Plate 1` and `1` are the same plate. Exports with `EXCLUDED` in the name are skipped.
2. **Makes runs.** Plates started on the same date at the same `temperature_c` are one run (or use a `run` column to split them differently). Run IDs are `{NODE}-RZ-{YYYYMMDD}-{nn}`, numbered in plate order (the run holding the lowest plate is 01); plate IDs are `{run_id}-P{n}` in natural order of their labels. Run details come from the sheet's columns. The plate reader (`instrument_id`, `instrument_serial`), `gain`, `operator_id`, `gear_type`, `site` and `oyster_source` come from the node file row in force on the plate's start date (latest `valid_from` on or before it; `apply_node_setup()` in `build.Rmd`), unless the sheet has a value for that plate. Any required detail still missing is listed in the run's `notes` and the run is flagged 9 (or `run_qc_flag` when given).
3. **Reads the exports** with the parser below, keeps only wells in the sheet, and flags overflow reads and `exclude` wells 4. Read times come from the export headers (converted with the node's time zone), or the date + nominal hours when an export has no clock time.
4. **Builds measurements** from the size sheet: one per oyster well, linked to that well's reads. Oysters need no ID: an untagged oyster's `measurement_id` is its plate and well, `{plate_id}-{well}` (e.g. `UW-RZ-20271021-01-P3-B4`), so any number of oysters works; a tagged oyster's is `{animal_id}-{YYYYMMDD}-{nn}`. `unit_id` is an optional free-text label (nothing is registered). In the processed tables an oyster's `animal_key` is its `animal_id`, or `unit|P{n}-well` when it has a unit, or `P{n}-well` (with the `run_id`, unique).

All dates of an experiment are combined and written to `processed/resazurin_runs_*`, `resazurin_reads_*` and `measurements_*` (dated by the last run). A corrected sheet is uploaded as `..._v2.csv`; the highest version of each sheet is used. The same checks the validator reports on a pull request are in `check_experiment()`.

**Built tables in raw/.** Older experiments whose `resazurin_runs`/`resazurin_reads` tables were made by hand stay readable: `process.Rmd` uses tables in `raw/` for experiments without plate metadata sheets.

**What the export parser detects for you:**

| | how |
|---|---|
| Plate format (96 / 48 / 24 / 12 / 6 well) | From the shape of the data grid: 12 / 8 / 6 / 4 / 3 columns, or the largest well for one-row-per-well tables. Checked against the file's "Plate Type" line. |
| Instrument layout | Agilent/BioTek Gen5 `Results` block; Thermo SkanIt `.xlsx` (`RFU` corner cell); any plate grid (Tecan Magellan or i-control incl. `<>` corner, Molecular Devices SoftMax Pro, BMG matrix, PerkinElmer, hand-made CSV), with tab, comma or semicolon delimiters and decimal commas; one-row-per-well tables (BMG CLARIOstar "Well / Raw Data", LIMS dumps). `.txt`, `.csv`, `.tsv`, `.xlsx`. |
| Read date/time | From the file header (or SkanIt's ISO time stamp), converted to ISO 8601 with your time zone's UTC offset. If a format carries no time, the run date plus the nominal `T<hours>` is used. |
| Excitation / emission / gain | From the header, e.g. `Excitation: 528/20, Emission: 590/20`, `Gain: 35`, SkanIt `Ex 530 nm, Em 590 nm` or BMG `Raw Data (530-20/590-20)`. If the exports don't record them, add `excitation_nm`, `emission_nm` and `gain` columns to the plate metadata sheet. |
| Saturated wells | `OVRFLW`, `Overflow`, `Sat` and similar become `NA` with `qc_flag = 4`. |

Gen5 binary `.xpt` files can't be read. Export the plate as text from Gen5 first.

To check what the parser sees in a new instrument's files before uploading, knit `pipeline/resazurin/plate_reader.Rmd` with the `files` parameter set to the exports folder:

```bash
Rscript -e 'rmarkdown::render("pipeline/resazurin/plate_reader.Rmd", output_dir = "outputs/html", params = list(files = "data/VIMS/C1-VIMS-tumbledemo/raw"))'
```

### 1.2 Process: built tables → results

```bash
Rscript -e 'rmarkdown::render("pipeline/resazurin/process.Rmd", output_dir = "outputs/html")'      # all experiments: build, then process
Rscript -e 'rmarkdown::render("pipeline/resazurin/process.Rmd", output_dir = "outputs/html",
  params = list(experiment = "C1-UW-heatpriming", size_metric = "length"))'
```

The report has a QC-flag table per experiment and every animal's metabolism curve, coloured by flag.

Process works per run, following sormi `01.00-resazurin-*.Rmd`:

1. **T0** is the earliest timepoint in the run. For each animal, `fold_change` = RFU / that animal's T0 RFU.
2. **Blank fold change** for each plate × timepoint = plate mean blank RFU / pooled mean blank RFU at T0. A run with no blanks gets 0, which means no background correction.
3. **`corrected_fc`** = fold_change − blank fold change.
4. **`metabolism`** = corrected_fc / size. Size is `shell_length_mm` (`size_metric=length`, the default) or `total_weight_g` (`weight`). The size comes from the read's `measurement_id`, or else from the unit's only measurement nearest the run date. The project-wide metric is still open as OQ-3.
5. **AUC**: the trapezoid rule over time for metabolism, plus the maximum corrected fold change.
6. **Curve characteristics** (sormi `03.5`), for both the `corrected_fc` and `metabolism` curves: baseline, final, peak and trough values and their times; total, early and late AUC and their ratio; initial slope; vmax and its time; minimum slope and its time; inflection time; metabolic scope; final delta; depression (absolute and index); resilience ratio; stability CV; and trajectory class.

**Plate consistency.** Every plate × timepoint read should cover the same number of wells. sormi drops plates that fail this check. Here they are kept and flagged 4.

**QC flags in the outputs** (the worst flag wins):

| Cause | Flag |
|---|---|
| Run flagged 3 or 4 | That flag |
| Size measurement flagged 3 or 4 | That flag |
| Some reads flagged 4 and left out | 3 |
| All but one read flagged 4 | 4 |
| Plate consistency failure | 4 |
| No size or no T0 read | 9, with metabolism and AUC `NA` |

Every reason is written in `notes`.

| Output (processed/) | One row per |
|---|---|
| `resazurin_summary_*` | Animal × run: AUC, max fold change, size, flag. This is a dictionary table. |
| `resazurin_metabolism_*` | Sample well × timepoint, with every intermediate value |
| `resazurin_curve_features_*` | Animal × run × curve (`corrected_fc` or `metabolism`) |

Processed files are rebuilt from scratch on every run and never edited by hand. Each file records the `pipeline_version`.

### 1.3 Experiment report: tables, figures and a data report

```bash
Rscript -e 'rmarkdown::render("pipeline/experiment_report.Rmd", output_dir = "outputs/html", params = list(experiment = "C1-VIMS-rzpilot"))'
```

This re-runs `process.Rmd` and `validate.Rmd` for the experiment, then writes:

| Where | What |
|---|---|
| `outputs/analysis/<NODE>/<EXP>/tables/` | `runs`, `analysis_data` (one row per animal), `auc_by_group`, `anova`, `pairwise`, `curve_features_by_group`, `trajectory_classes`, `qc_flagged`, `temperature_readings` (every reading with its run, plate and target) and `temperature_summary` (per plate × timepoint: n, mean, sd, min, max, target, deviation, check) |
| `outputs/analysis/<NODE>/<EXP>/figures/` | Raw fluorescence by plate (one figure per run start date), `temperature_by_run` (well temperatures over time, one panel per run: readings, plate means, target and ±2 °C band), every animal's curve, mean ± SE by group, AUC by group, AUC by plate |
| `outputs/data_reports/<NODE>/<EXP>/data_report_<EXP>_<YYYYMMDD>.md` | A readable summary: the experiment, what data are in the repo, validation results, runs and SOP deviations, QC flags, results and links to every file. Its figures are copied into `..._files/` so an old report keeps showing the data as they were that day. |

**Temperature check.** The validator (`check_experiment()`) warns when an experiment has no temperature log, when a plate has fewer than `TEMP_MIN_N` = 3 readings at a timepoint, or when a plate's mean at a timepoint is more than `TEMP_TOL_C` = 2 °C from its `temperature_c` target; readings for a plate that isn't in the metadata, non-numeric timepoints or temperatures outside -5 to 60 °C are errors. The report's *Incubation temperatures* section summarises each run and lists the plate/timepoints that were off; they also appear in its notes. Both constants are set at the top of `build.Rmd`.

The analysis folder is replaced on every run; data reports are kept, one per date, with a `README.md` index (newest first).

**Groups and statistics.** Groups come from the data where they vary (`incubation_temp_c` across runs, `family_id` from the plate metadata sheets) and from the extra columns of the plate metadata sheets (e.g. `treatment`, `tumbled`, `line`). An extra column is used when it has 2 or more values and at most half as many values as animals. The response is each animal's AUC (`metabolism` when every animal has a shell size, otherwise `corrected_fc`). The model is a two-way ANOVA with interaction (additive with three or more factors). When there are at least three plates with two or more animals each, plate is an error stratum, giving the split-plot ANOVA: factors that change between plates (temperature) are tested against plate-to-plate variation, factors within plates (tumbling) against animal-to-animal variation. Pairwise comparisons are Holm-adjusted t-tests.

**Automatically on pull requests.** The `Experiment reports` workflow (`.github/workflows/reports.yml`) runs this notebook for each experiment whose raw data a pull request changes, and commits the processed tables, analysis outputs and data report to the pull request. See [repo setup](#3-repo-setup-admins-one-time) for the one-time token it needs.

### 1.4 Analyze: families and phenotype prediction

```bash
Rscript -e 'rmarkdown::render("pipeline/resazurin/analyze.Rmd", output_dir = "outputs/html")'   # family statistics only
Rscript -e 'rmarkdown::render("pipeline/resazurin/analyze.Rmd", output_dir = "outputs/html",
  params = list(phenotype = "family_survival.csv", primary = "composite_score", contexts = "contexts.csv"))'   # + prediction
```

- **Family statistics** (sormi `03.5`). For each experiment, curve and feature, the model `feature ~ family` is fit with animals as the units. The output reports F, p, Kruskal-Wallis p, η², ω² and the maximum pairwise standardized difference. Features are ranked by BH-adjusted p plus η², the top five get Tukey pairwise comparisons, and trajectory classes are counted per family. Families come from the `family_id` column of the plate metadata sheets (read by `experiment_wells()`), else from `metadata/units.csv`, else from the animal ID for tagged animals.
- **Phenotype prediction** (sormi `04`). Feature means are taken per family within each context, plus a pooled "all" context. The phenotype CSV has `family_id` plus numeric phenotype columns, where higher means hardier. The steps are:
  1. Screen each feature by Spearman and Pearson correlation with the phenotype (≥ 6 families).
  2. Run leave-one-family-out cross-validation (`phenotype ~ feature`) on the top three features per context × curve.
  3. Build a **resazurin index**: the mean of sign-aligned z-scores of the four best features in the best context, itself cross-validated.

  `contexts.csv` (`experiment_id,context`) groups experiments by stress condition, for example `sw_heat` or `freshwater_rt`. Without it, each experiment is its own context. Records flagged 4 or 9 are left out.

One difference from sormi `04`: only curve features are screened. In `04`, metadata columns that happened to be numeric (`round_group`, `cup_id_group`) were screened as if they were features.

### 1.5 Verification

Run these after any change to the pipeline. Each is a notebook; knit it in RStudio (the sormi tests need the `sormi` parameter), or run:

```bash
t() { Rscript -e "e <- new.env(); rmarkdown::render('pipeline/resazurin/tests/$1.Rmd', output_dir = 'outputs/html', envir = e, params = list($2)); quit(status = as.integer(e\$fails > 0))"; }
t test_plate_reader                                      # 8 export formats, 96/48/24/12/6 wells, overflow, metadata
t test_upload                                            # the three-file upload in raw/: build, process, validate, report (no outside data)
git clone https://github.com/RobertsLab/sormi-assay-development /tmp/sormi
t test_sormi_regression 'sormi = "/tmp/sormi"'           # 12 experiments: corrected_fc, metabolism, AUC
t test_sormi_features   'sormi = "/tmp/sormi"'           # curve features, family stats, LOFO-CV, index
t test_end_to_end       'sormi = "/tmp/sormi"'           # real Gen5 exports + sheets -> build -> process -> validate
```

As of 2026-11-25 (after conversion to R Markdown), all of these match the published sormi outputs:

- **Normalization.** All 12 experiments with outputs match exactly: 96-, 24- and 12-well plates, with and without blanks.
- **Curve features.** All 1,936 curves match. The one exception is four timing values where two slopes are exactly tied, after sormi's CSV rounding, and a different one of the tied pair is picked.
- **Family statistics and prediction.** Every family statistic, correlation, cross-validation result and index value matches to within 1e-8.
- **End to end.** Uploading the raw 33 °C exports with a plate metadata and size sheet reproduces sormi's AUCs to 4e-10.

Re-run on 2026-12-01 after raw data moved into dated folders (`raw/<YYYYMMDD>/`): all four tests above pass, the new `test_dated_folders` passes, and the end-to-end AUCs still match sormi to 4e-10.

Re-run on 2026-12-02 after the switch to the three-file upload (exports + plate metadata sheet + size sheet, built by `build.Rmd`; `ingest.Rmd` and the layout file retired): all five tests pass, and the end-to-end AUCs still match sormi to 4e-10.

Re-run on 2026-12-02 after going back to one flat `raw/` folder per experiment (no date subfolders; plates identified by start date + label): `test_upload` (replaces `test_dated_folders`) and the other four tests pass, and the end-to-end AUCs still match sormi to 4e-10.

---

## 2. Data dictionary and validator rules

These files define the standards for this repo. The validator (`pipeline/validate.Rmd`) and the pipeline (`pipeline/resazurin/`) read them, so changing a rule here changes what is enforced.

**Where the validator's results go.** `validate.Rmd` reports each problem in four places: the knitted HTML (uploaded by the workflow as the `validation-report` artifact); the Actions log (a `DATA VALIDATION FAILED/PASSED` block printed to stderr, which knitr doesn't capture); the run's Summary page (a markdown table written to `$GITHUB_STEP_SUMMARY`); and GitHub annotations (`::error` / `::warning` with the file and, for a single row, the line), which also show in the pull request's *Files changed* tab. GitHub shows at most 10 error and 10 warning annotations per step; the Summary table and the log list every problem.

### 2.1 Source of truth: the EC-reviewed workbook

The **Oyster CAP Data Dictionary** workbook (`Oyster_CAP_Data_Dictionary_v0.1.xlsx`, on Drive) is what the Executive Committee and node leads review. The CSVs below are generated from it, so **do not edit them by hand**:

```bash
pip install openpyxl
python3 pipeline/tools/build_dictionary.py "path/to/Oyster_CAP_Data_Dictionary_vX.Y.xlsx"
```

The build then applies **`dictionary_amendments.csv`**, which holds changes proposed in this repo that are not in the workbook yet. Every amended row has `status = Proposed`. When the EC accepts an amendment into the workbook, delete it from the amendments file. `DICTIONARY_VERSION` records which workbook built the current files.

| file | what it is | edited by |
|---|---|---|
| `data_dictionary.csv` | One row per field: type, unit, format, vocabulary, ID pattern, range, expected value, max length, required (yes/no/cond), access tier, primary key, foreign key, source, status | Generated |
| `tables.csv` | Every table: grain, primary key, who submits it, cadence, destination, and where it lives in the repo (`raw`, `processed`, `metadata/…`, or `never in this repo`) | Generated |
| `vocab.csv` | Controlled vocabularies, including the inline lists from the workbook (named `table.field`) | Generated |
| `id_scheme.csv`, `conventions.csv`, `open_questions.csv` | Copied from the workbook | Generated |
| `dictionary_amendments.csv` | Proposed changes not yet in the workbook | Data manager, via PR |
| `experiments.csv` | Registry of repo experiment IDs | Uploader, in the first PR of an experiment |
| `nodes/<NODE>.csv` | Each node's setup, one row per period from `valid_from`: usual operator (initials), plate reader make/model and serial, gain, gear type, site, oyster source. Fills those run details for every plate started in that period; checked by the validator's *Node metadata files* section | Each node, via PR (add a row when something changes) |
| `ID_LOG.md` | Readable log of every code in use, the next free codes and the node setups, built from `metadata/` and the data by `pipeline/id_log.Rmd` | Generated (on every pull request) |

### 2.2 How the workbook's rules are enforced

| Workbook column | Validator rule |
|---|---|
| `data_type` | `decimal`, `integer`, `date` (YYYY-MM-DD), `datetime` (ISO 8601 with offset), `boolean` (TRUE/FALSE), `categorical` |
| `vocab:<name>` or `a \| b \| c` | Value must be in `vocab.csv`. Semicolon lists are checked item by item. |
| `ID_Scheme: …`, `{run_id}-P{n}`, `P01-P99`, … | Regular expression in the `pattern` column |
| `0-120`, `>0`, `-90 to 90` | `range` column, written in interval notation: `[0,120]`, `(0,)` |
| `expected 111` | Warning if the value differs from what the SOP expects |
| `max 500 chars` | Maximum length |
| `FK table.field` | The value must exist in that table, or in `experiments.csv` |
| required `Y` / `N` / `Cond` | `Y`: never blank. `NA` is allowed only when the record's `qc_flag` is 4 (fail) or 9 (missing). Blanks are never valid. |
| access `Restricted` | The field must be `NA` in this repo |
| table that is all Restricted / Confidential | The file is rejected anywhere in `data/` |

### 2.3 Proposed amendments (in `dictionary_amendments.csv`)

| Change | Why |
|---|---|
| `resazurin_runs.experiment_id` | Links each run to its repo experiment folder |
| `resazurin_runs.sop_deviations` (required; `none` if none) | Deviations are required metadata |
| `resazurin_reads.measurement_id` | Ties a well to the size measurement used to normalize it. Without it, a unit with several measured animals is ambiguous. |
| `measurements.measurement_id` format `{plate_id}-{well}`; `unit_id` optional; `animal_key` `P{n}-well` | Oysters need no unit or individual ID: each is identified by its plate and well, so experiments with thousands of oysters work (2026-12-02) |
| `resazurin_reads.qc_flag`, `notes` | Overflow/saturated reads and wells marked `exclude` in the plate metadata sheet are flagged 4 when the tables are built |
| `physiology.qc_flag`, `notes` | It was the only lab table without a flag |
| `container_format` code `6_well` | The pipeline reads 96-, 48-, 24-, 12- and 6-well plates |
| New processed tables `resazurin_metabolism`, `resazurin_curve_features` | Pipeline outputs (sormi 01.00 / 03.5) |
| Registry `experiments` | Serves the repo layout (one folder per experiment) |
| No `units`, `operators` or `instruments` registries; `operator_id`, `instrument_id`, `sensor_id` and `unit_id` are free text (no FK, no ID pattern); `resazurin_runs` gains `instrument_serial`, `gear_type`, `site`, `oyster_source`; `experiments.contact_operator_id` holds initials | Each node describes its setup once in `metadata/nodes/<NODE>.csv`, which fills these run details, so people, plate readers and gear need no codes (2026-12-02). Field names are kept as in the workbook |

### 2.4 Differences from the workbook that need an EC decision

- **File names.** The workbook says `{table}_{NODE}_{CYCLE}_{YYYYMMDD}_v{n}.csv`. This repo uses `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, where the experiment ID (`C1-UW-shortname`) already contains the cycle and node. That lets one experiment be one folder and one pull request.
- **`resazurin_summary.auc`.** It is computed as in Huffmyer et al. / sormi: the AUC of blank-corrected fold change divided by size. Its magnitude therefore depends on the size metric chosen (OQ-3).

---

## 3. Repo setup (admins, one time)

These settings live on github.com, not in files, so they have to be set by a repo admin.

### 3.1 Protect `main`

Go to **Settings → Rules → Rulesets → New ruleset → New branch ruleset**.

- **Name:** `protect-main`. **Enforcement:** Active.
- **Target branches:** Add target → *Include default branch*.
- Tick these rules:
  - **Restrict deletions**
  - **Block force pushes**
  - **Require a pull request before merging**, with *Required approvals* = 1 and *Dismiss stale approvals when new commits are pushed*. Also tick *Require review from Code Owners* once CODEOWNERS is filled in (3.3).
  - **Require status checks to pass**: click *Add checks* and choose **validate** (the check appears after the workflow has run once, so open any PR first).
- **Bypass list:** add yourself (Repository admin) **only** if you want to be able to merge in an emergency.
- Click **Create**.

### 3.2 Settings → General

- **Pull Requests:** tick *Automatically delete head branches*. Optionally untick *Allow merge commits* and keep *Allow squash merging*, so each upload is one commit on `main`.

### 3.3 CODEOWNERS

Edit `.github/CODEOWNERS`: replace the placeholder usernames and remove the leading `# `. Code owners are automatically requested as reviewers.

### 3.4 Label for exceptional raw-file changes

Go to **Issues → Labels → New label** and create `raw-change-approved`. When a PR has this label, the validator reports changes to merged raw files as warnings instead of errors. Use it only for deliberate restructures (like the 2026-12 restructure PR) and never for ordinary corrections, which should be `_v{n+1}` files.

### 3.5 Actions permissions

Go to **Settings → Actions → General** and allow GitHub Actions (the default). Under **Workflow permissions**, choose *Read and write permissions*: the `Experiment reports` workflow commits each experiment's processed tables, analysis outputs and data report to the pull request.

### 3.6 Token for the report commits

A commit pushed with GitHub's built-in token doesn't start other workflows, so after the report commit the **validate** check would not run on the pull request's new last commit, and the PR would wait for it. To avoid that, give the workflow a token of its own:

1. On github.com, go to your profile **Settings → Developer settings → Fine-grained tokens → Generate new token**. Resource owner: the `oyster-broodstock` organization. Repository access: only `predictive-phenotyping`. Permissions: **Contents: Read and write**. Choose an expiry (e.g. one year) and put a reminder in your calendar to renew it.
2. In the repo, go to **Settings → Secrets and variables → Actions → New repository secret**. Name: `REPORTS_TOKEN`. Paste the token.

Without the secret the workflow still runs and commits; push any small change to the branch (or close and reopen the PR) to make the check run again.

### 3.7 People

Invite node members under **Settings → Collaborators and teams** with the *Write* role. Branch protection stops them from changing `main` directly. Give *Maintain* or *Admin* only to data managers.
