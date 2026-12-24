# Technical guide

For data managers, analysts and repo admins: how the resazurin pipeline works, how the data dictionary and validator rules are built, and the one-time GitHub settings. **Uploaders don't need this page**; they use the [upload guide](upload_guide.md).

[← Back to the main page](../README.md)

**Contents:** [1. Resazurin pipeline](#1-resazurin-pipeline) · [2. Data dictionary and validator rules](#2-data-dictionary-and-validator-rules) · [3. Repo setup (admins, one time)](#3-repo-setup-admins-one-time)

---

## 1. Resazurin pipeline

This pipeline takes plate-reader exports and turns them into curve characteristics and family phenotype predictions. It is written as R Markdown notebooks and is a base-R port of the RobertsLab analysis in [`sormi-assay-development/Resazurin/code`](https://github.com/RobertsLab/sormi-assay-development/tree/main/Resazurin/code) (Huffmyer et al. 2025, *From Blue to Pink*). Since 2026-12-04 the blank correction, size normalization and linear-phase check follow the Resazurin SOP v0.1 (section 13); with `method = "sormi"` it still reproduces the sormi analysis exactly (see [Verification](#15-verification)).

```
data/<NODE>/<EXP>/raw/   what people upload, all days of the experiment together (no subfolders):
        │                 <start date>_..._P<##>_T<hours>.xlsx  +  datasheet_<EXP>.xlsx (Runs, Wells, Sizes, Temperatures, Survival)
        │  pipeline/validate.Rmd              checks the upload (also runs on every pull request)
        │  pipeline/resazurin/process.Rmd
        │     1. build.Rmd                exports + sheets -> runs, reads, measurements (autodetect plate format, times, ex/em, gain)
        │     2. normalize -> linear-phase check -> AUC -> curve features             (SOP 13 + sormi 03.5)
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
| `build.Rmd` | — (reads the datasheet or the separate sheets, checks an experiment's raw folder, builds runs/reads/measurements) |
| `normalize.Rmd` | Resazurin SOP 13 (and sormi `01.00` for the regression tests) |
| `features.Rmd` | sormi `03.5` |
| `predict.Rmd` | sormi `04` |
| `../oystercap.Rmd` | Shared helpers |

**Requirements.** Knitting needs R (≥ 4.1) and the `rmarkdown` package; RStudio includes pandoc. The code itself uses only base R. Reading `.xlsx` exports also needs the `readxl` package. Reports go to `outputs/html/` when rendered from the command line as shown below (`outputs/html/` is not committed).

### 1.1 Build: upload files → runs, reads and measurements

People upload two things into the experiment's `data/<NODE>/<EXP>/raw/` folder, all days together (see the [upload guide](upload_guide.md#3-what-you-upload-two-things)): the plate-reader exports and the datasheet. Its tabs follow the Resazurin SOP v0.1 run worksheet (Appendix A). The column list is kept in one place, `pipeline/tools/make_templates.py`, which writes `docs/templates/datasheet_TEMPLATE.xlsx` (with drop-down lists and column notes) and the CSV templates.

| File / tab | Name | Holds |
|---|---|---|
| Plate-reader exports | `<YYYYMMDD>_..._P<##>_T<hours>.<xlsx/csv/txt>` (SOP 9.7) or `<YYYYMMDD>_plate<n>_T<hours>.<ext>`; date = the day the plate was started | One plate at one timepoint |
| Datasheet | `datasheet_<EXP>.xlsx` (several are combined; a file named `..._v2` replaces the same name without it, but correcting the file in place is the normal way). Each tab is read as a sheet (`file.xlsx::Tab` in messages) | the five tabs below |
| ↳ **Runs** (or `run_sheet_<EXP>.csv`) | | One row per plate, or per start date with `plate` empty (a plate's own row wins): `temperature_c`, `life_stage`, `species`, `container` (plate/cup), `sop_version`, `operator`, lots (`resazurin_lot`, `dmso_lot`, `antibiotic_lot`), `stock_id`, `solution_batch_id`, `solution_prep_date`, `salinity_ppt`, `solution_temp_c`, `volume_ul`, `read_protocol`, ex/em and bandwidths, `gain`, `incubator_id`, `incubator_position`, `logger_id`, `randomized_families`/`_loading`/`_positions` (Y/N), `fill_start`/`fill_end`, `sop_deviations`, `run_qc_flag`/`run_notes`, `signed_off_by`. Merged onto the wells by `merge_run_sheet()`; values win over the same columns on the Wells tab |
| ↳ **Wells** (or `plate_metadata_<EXP>.csv`) | | One row per used well: `date`, `plate`, `well`, `well_type` (sample/blank), `family_id`, `treatment` and any extra columns (group factors), optional `tank` (→ `unit_id`), `tag_id` (→ `animal_id`), `sample_id`, `cup_id`, `blank_group`, `exclude`/`exclude_reason`, `notes`. Older uploads also carry the run details here |
| ↳ **Sizes** (or `sizes_<EXP>.csv`) | | One row per oyster: `date`, `plate`, `well`, `shell_area_mm2` (SOP 11), `image_file`, optional `feret_mm`, `qc_flag`, `notes`; older uploads `shell_length_mm` |
| ↳ **Temperatures** (or `temperature_<EXP>.csv`) | | One row per plate × read (SOP 9.5): `date`, `plate`, `timepoint_h`, `time_out`, `read_time`, `time_in`, `well`, `temperature_c`. Read by `experiment_temperatures()` for the report; not a dictionary table |
| ↳ **Survival** (or `survival_<EXP>.csv`) | | One row per oyster × check (SOP 10): `date`, `plate`, `well`, `timepoint_h`, `check_time`, `dead` (1/0), `damaged` (Y). Read by `experiment_survival()`; not a dictionary table |
| Node metadata file (in `metadata/`, not `raw/`) | `metadata/nodes/<NODE>.csv` | One row per period of a node's setup: `node`, `valid_from` (YYYYMMDD), `operator` (initials), `plate_reader` (required), `plate_reader_serial`, `gain`, `gear_type`, `site`, `oyster_source`, `notes` |

Column names are matched loosely (`build.Rmd`: `META_ALIASES`, `RUN_FIELDS`, `SIZE_ALIASES`, `TEMP_ALIASES`, `SURV_ALIASES`), so the older names keep working.

`build.Rmd` (run by `process.Rmd` for every experiment with a datasheet or plate metadata sheet) combines the sheets, then, for each plate start date:

1. **Matches files to plates.** A plate is its start date (the 8 digits at the front of the export name) plus its label, so a label can be reused on another date. The timepoint is the `T<hours>` at the end of the export name; the plate label is the part of the name starting with `plate` (`20250610_21C_plate1_T0.txt` → plate `1`), or a `P##` part (`20261111_VIMS_juv_36C_P03_T1.5.xlsx` → plate `3`; leading zeros are dropped), or else the part between the date and the timepoint (`20260624_round1_T3.txt` → `round1`). Labels in the sheet are matched the same way, so `plate1`, `Plate 1` and `1` are the same plate. Exports with `EXCLUDED` in the name are skipped.
2. **Makes runs.** Plates started on the same date at the same `temperature_c` are one run (or use a `run` column to split them differently). Run IDs are `{NODE}-RZ-{YYYYMMDD}-{nn}`, numbered in plate order (the run holding the lowest plate is 01); plate IDs are `{run_id}-P{n}` in natural order of their labels. Run details come from the sheet's columns. The plate reader (`instrument_id`, `instrument_serial`), `gain`, `operator_id`, `gear_type`, `site` and `oyster_source` come from the node file row in force on the plate's start date (latest `valid_from` on or before it; `apply_node_setup()` in `build.Rmd`), unless the sheet has a value for that plate. Any required detail still missing is listed in the run's `notes` and the run is flagged 9 (or `run_qc_flag` when given). For a run under SOP 0.1 (`protocol_version` 0.1.x) the required details include `life_stage`, `stock_id`, `solution_batch_id`, `salinity_ppt`, `incubator_id` and `randomized_families`. `sop_version` `0.1` is stored as `0.1.0`.
3. **Reads the exports** with the parser below, keeps only wells in the sheet, and flags overflow reads, `exclude` wells and oysters marked `damaged` on the Survival tab 4. Read times come from the export headers (converted with the node's time zone), or the date + nominal hours when an export has no clock time.
4. **Builds measurements** from the Sizes tab (`shell_area_mm2`, `image_file`, `feret_mm` and any lengths): one per oyster well, linked to that well's reads. Oysters need no ID: an untagged oyster's `measurement_id` is its plate and well, `{plate_id}-{well}` (e.g. `UW-RZ-20271021-01-P3-B4`), so any number of oysters works; a tagged oyster's is `{animal_id}-{YYYYMMDD}-{nn}`. `unit_id` is an optional free-text label (nothing is registered). In the processed tables an oyster's `animal_key` is its `animal_id`, or `unit|P{n}-well` when it has a unit, or `P{n}-well` (with the `run_id`, unique).

All dates of an experiment are combined and written to `processed/resazurin_runs_*`, `resazurin_reads_*` and `measurements_*` (dated by the last run). A sheet is corrected by editing it in place (git keeps the old version). Older uploads used `..._v2` copies; where both exist, the highest version of a sheet is used. The same checks the validator reports on a pull request are in `check_experiment()`. For uploads with a datasheet or run sheet it also checks the SOP: run details the SOP asks for (warning), Y/N and number formats, fewer than 3 blanks on a plate (SOP 9.1, warning), randomization marked N (warning), a temperature at every read of every plate (warning), Survival rows that match an oyster, and a node file row in force that still has empty `operator`, `plate_reader_serial`, `gear_type`, `site` or `oyster_source` or is marked unfinished in its notes (warning, pointing to [upload guide §2](upload_guide.md#2-check-your-nodes-setup-file)).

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
  params = list(experiment = "C1-UW-heatpriming", size_metric = "area"))'
```

The report has a QC-flag table per experiment and every animal's metabolism curve, coloured by flag.

Process works per run, following the Resazurin SOP v0.1, section 13 (`method = "sop"`, the default):

1. **T0** is the earliest timepoint in the run. Every well, blank or oyster, is divided by its own T0 RFU (SOP 13.2): `fold_change`.
2. **Blank fold change** (SOP 13.3) = the mean of the blanks' fold changes on the same plate and timepoint. Cups: blanks and oysters with the same `blank_group` (e.g. the treatment) are corrected together. A run with no blanks gets 0 (no background correction); a plate without usable blanks in a run that has them gets `NA`.
3. **`corrected_fc`** = fold_change − blank fold change (SOP 13.4).
4. **`metabolism`** = corrected_fc / size (SOP 13.5). `size_metric = "auto"` (the default) uses `shell_area_mm2` when the experiment has shell areas, else `shell_length_mm`; `area`, `length` or `weight` force one. The size comes from the read's `measurement_id`, or else from the unit's only measurement nearest the run date.
5. **Linear phase** (SOP 13.6, `linear_phase_check()` in `normalize.Rmd`): for each plate, the mean corrected fold change of its oysters over time. If the rise over the last read interval (per hour) is less than 10% (`PLATEAU_FRACTION`) of the fastest interval, the signal has levelled off before the final read and the plate's animals are flagged 3.
6. **Survival** (SOP 10): `alive_post_assay` is `FALSE` when the oyster was scored dead at its last check on the Survival tab, `TRUE` when alive, `NA` without checks.
7. **AUC**: the trapezoid rule over time for metabolism, plus the maximum corrected fold change.
8. **Curve characteristics** (sormi `03.5`), for both the `corrected_fc` and `metabolism` curves: baseline, final, peak and trough values and their times; total, early and late AUC and their ratio; initial slope; vmax and its time; minimum slope and its time; inflection time; metabolic scope; final delta; depression (absolute and index); resilience ratio; stability CV; and trajectory class.

`method = "sormi"` keeps the original sormi `01.00` blank correction (the plate's mean blank RFU at each timepoint divided by the mean of all the run's blanks at T0). The two differ only in step 2; the sormi regression tests use it. `PIPELINE_VERSION` is `rz-pipeline v2.0.0` since the SOP method became the default.

**Plate consistency.** Every plate × timepoint read should cover the same number of wells. sormi drops plates that fail this check. Here they are kept and flagged 4.

**QC flags in the outputs** (the worst flag wins):

| Cause | Flag |
|---|---|
| Run flagged 3 or 4 | That flag |
| Size measurement flagged 3 or 4 | That flag |
| Some reads flagged 4 and left out | 3 |
| All but one read flagged 4 | 4 |
| Plate consistency failure | 4 |
| Signal levelled off before the final read (linear-phase check) | 3 |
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
| `outputs/data_reports/<NODE>/<EXP>/data_report_<EXP>_<YYYYMMDD>.md` | A readable summary: the experiment, what data are in the repo, validation results, runs and SOP deviations, QC flags, results, the **Resazurin SOP checks** (groups with fewer than 20 animals, SOP 9.1; plates that failed the linear-phase check, SOP 13.6; survival and the AUC of survivors vs animals that died, SOP 10 and 13.7, also in `tables/auc_by_survival`) and links to every file. Its figures are copied into `..._files/` so an old report keeps showing the data as they were that day. |

**Temperature check.** The validator (`check_experiment()`) warns when an experiment has no temperatures, when a plate read has no temperature reading (SOP 9.5: one sentinel well or blank per read), or when a plate's mean at a timepoint is more than `TEMP_TOL_C` = 2 °C from its `temperature_c` target; readings for a plate that isn't in the metadata, non-numeric timepoints or temperatures outside -5 to 60 °C are errors. The report's *Incubation temperatures* section summarises each run and lists the plate/timepoints that were off; they also appear in its notes. Both constants are set at the top of `build.Rmd`.

The analysis folder is replaced on every run; data reports are kept, one per date, with a `README.md` index (newest first).

**Groups and statistics.** Groups come from the data where they vary (`incubation_temp_c` across runs, `family_id` from the plate metadata sheets) and from the extra columns of the plate metadata sheets (e.g. `treatment`, `tumbled`, `line`). An extra column is used when it has 2 or more values and at most half as many values as animals. The response is each animal's AUC (`metabolism` when every animal has a shell size, otherwise `corrected_fc`). The model is a two-way ANOVA with interaction (additive with three or more factors). When there are at least three plates with two or more animals each, plate is an error stratum, giving the split-plot ANOVA: factors that change between plates (temperature) are tested against plate-to-plate variation, factors within plates (tumbling) against animal-to-animal variation. Pairwise comparisons are Holm-adjusted t-tests.

**Automatically on pull requests.** The `Experiment reports` workflow (`.github/workflows/reports.yml`) runs this notebook for each experiment whose raw data a pull request changes, and commits the processed tables, analysis outputs and data report to the pull request. See [repo setup](#3-repo-setup-admins-one-time) for the one-time token it needs.

**Pull requests from a fork** (an uploader's own copy of the repo, e.g. `someone/predictive-phenotyping`) can't receive commits from the workflow, so it skips them. Add uploaders as collaborators so they upload to a branch of this repo instead. To make reports for data that arrived without them, run the workflow by hand: **Actions → Experiment reports → Run workflow** on `main`, with the experiment ID(s) or empty for all. Because `main` is protected, the run pushes its results to a new branch `reports/<date>-run<n>` and opens a pull request for the data manager to merge (opening it automatically needs the `REPORTS_TOKEN` secret, 3.6; without it the run leaves the branch and a warning, and you open the pull request yourself).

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
t test_upload                                            # the older separate-sheet upload in raw/: build, process, validate, report (no outside data)
t test_sop_upload                                        # SOP v0.1: datasheet workbook, P## file names, shell area, SOP blank correction, linear phase, survival
git clone https://github.com/RobertsLab/sormi-assay-development /tmp/sormi
t test_sormi_regression 'sormi = "/tmp/sormi"'           # 12 experiments: corrected_fc, metabolism, AUC
t test_sormi_features   'sormi = "/tmp/sormi"'           # curve features, family stats, LOFO-CV, index
t test_end_to_end       'sormi = "/tmp/sormi"'           # real Gen5 exports + sheets -> build -> process -> validate
```

As of 2026-12-04, all of these pass. The sormi tests run with `method = "sormi"` and match the published sormi outputs:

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
| `data_type` | `decimal`, `integer`, `date` (YYYY-MM-DD in data tables; YYYYMMDD only in `metadata/experiments.csv`), `datetime` (ISO 8601 with offset), `boolean` (TRUE/FALSE), `categorical` |
| `vocab:<name>` or `a \| b \| c` | Value must be in `vocab.csv`. Semicolon lists are checked item by item. |
| `ID_Scheme: …`, `{run_id}-P{n}`, `P01-P99`, … | Regular expression in the `pattern` column |
| `0-120`, `>0`, `-90 to 90` | `range` column, written in interval notation: `[0,120]`, `(0,)` |
| `expected 111` | Warning if the value differs from what the SOP expects |
| `max 500 chars` | Maximum length |
| `FK table.field` | The value must exist in that table, or in `experiments.csv` |
| required `Y` / `N` / `Cond` | `Y`: must have a value. An empty cell or `NA` (the two mean the same) is allowed only when the record's `qc_flag` is 4 (fail) or 9 (missing). Optional columns may be left empty. |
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
| Resazurin SOP v0.1 (2026-12-04): `resazurin_runs` gains the run worksheet fields (`container`, `life_stage`, `species`, `stock_id`, `solution_batch_id`, `solution_prep_date`, `salinity_ppt`, `solution_temp_c`, `dmso_lot`, `antibiotic_lot`, `read_protocol`, ex/em bandwidths, `incubator_id`, `incubator_position`, `logger_id`, three `randomized_*` Y/N, `fill_start`, `fill_end`, `signed_off_by`); `resazurin_reads.blank_group`; `measurements.shell_area_mm2`, `feret_mm`, `image_file`; `shell_length_mm` optional; `size_metric` code `area`; `alive_post_assay` = alive at the last survival check | The SOP's run worksheet (Appendix A), size by projected shell area (SOP 11), survival scoring (SOP 10) and the blank correction of SOP 13.3 |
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
- **Bypass list:** **Add bypass → Repository admin** (bypass mode *Always*). Keep the data manager as the only admin (**Settings → Collaborators and teams**: everyone else *Write*), so only they can merge.
- **Target branches:** Add target → *Include default branch*.
- Tick these rules:
  - **Restrict updates**: only the bypass list (the data manager) can push to or merge into `main`.
  - **Restrict deletions**
  - **Block force pushes**
  - **Require a pull request before merging**, with *Required approvals* = **0** and *Require review from Code Owners* **unticked**. Every change still goes through a pull request (so the check runs and there is a record), but no separate reviewer is needed: the data manager merging it is the approval. (GitHub never lets you approve your own pull request, so 1 required approval would mean asking someone else every time.)
  - **Require status checks to pass**: click *Add checks* and choose **validate** (the check appears after the workflow has run once, so open any PR first).
- Click **Create**.

When merging, the data manager reads the robot's comment and the data report first. If the check is red but the merge has to happen anyway, the admin bypass shows a *Merge without waiting for requirements* box; use it only deliberately.

### 3.2 Settings → General

- **Pull Requests:** tick *Automatically delete head branches*. Optionally untick *Allow merge commits* and keep *Allow squash merging*, so each upload is one commit on `main`.

### 3.3 CODEOWNERS (optional)

`.github/CODEOWNERS` is all commented out, so nobody is asked to review automatically. To have someone notified of pull requests touching part of the repo, replace a placeholder username and remove the leading `# ` on that line. They are then *requested* as reviewers; because *Require review from Code Owners* is off, their approval is not required to merge.

### 3.4 Corrections to raw files

Since 2026-12-05, files in `raw/` may be corrected or renamed in place through a pull request; git's history is the record of what was submitted and when (a file's **History** on GitHub, or `git log -p -- <file>`). No label is needed. The validator only warns when a pull request **deletes** a raw file, so the reviewer can confirm it was meant. The `raw-change-approved` label used before is no longer read, and can be deleted under **Issues → Labels**.

### 3.5 Actions permissions

Go to **Settings → Actions → General** and allow GitHub Actions (the default). Under **Workflow permissions**, choose *Read and write permissions*: the `Experiment reports` workflow commits each experiment's processed tables, analysis outputs and data report to the pull request, and the `Validate data` workflow posts its result as a comment on the pull request (it asks for `pull-requests: write` in `validate.yml`). If your organization restricts workflow permissions, allow at least that.

**Known warnings.** `metadata/known_warnings.csv` (`file`, `message`, `reason`, `approved_by`, `date`) lists warnings the data manager has accepted for files that won't change. `validate.Rmd` (chunk *acknowledged*) drops a warning when its file matches `file` (exactly, or anything under it when `file` ends in `/`) and its text contains `message` (case-insensitive). Those warnings leave `issues` and `n_warn`, so they are missing from the log, summary, PR comment and data reports; they are listed in the HTML report, and rows that no longer match anything are listed there too so they can be removed. Errors are never dropped.

**The validation comment.** `validate.Rmd` writes `outputs/html/validation_comment.md` (problems in the files the pull request changes first; errors elsewhere in the repo in their own section; warnings about untouched files folded away; at most 40 rows per table). The workflow's *Post the result on the pull request* step posts a new comment marked `<!-- oystercap-validation -->` for every run, at the bottom of the conversation where people look (and GitHub notifies them), and collapses the earlier ones as *outdated* (GraphQL `minimizeComment`; if that isn't allowed it prefixes them with an "Outdated" note). A `concurrency` group cancels a run still going for an older push, so the newest result is always the last comment. Pull requests from forks get no comment (their token can't write); their results stay on the check's Summary page.

### 3.6 Token for the report commits

A commit pushed with GitHub's built-in token doesn't start other workflows, so after the report commit the **validate** check would not run on the pull request's new last commit, and the PR would wait for it. To avoid that, give the workflow a token of its own:

1. On github.com, go to your profile **Settings → Developer settings → Fine-grained tokens → Generate new token**. Resource owner: the `oyster-broodstock` organization. Repository access: only `predictive-phenotyping`. Permissions: **Contents: Read and write**. Choose an expiry (e.g. one year) and put a reminder in your calendar to renew it.
2. In the repo, go to **Settings → Secrets and variables → Actions → New repository secret**. Name: `REPORTS_TOKEN`. Paste the token.

Without the secret the workflow still runs and commits; push any small change to the branch (or close and reopen the PR) to make the check run again.

### 3.7 People

Invite node members under **Settings → Collaborators and teams** with the *Write* role. Branch protection stops them from changing `main` directly. Give *Maintain* or *Admin* only to data managers.

---

## 4. Reference: rules, folders and tables

The rules the validator checks, the full folder map and the tables, moved here from the front page (2026-12-04).

### 4.1 The rules on one page

| | Rule | Example |
|---|---|---|
| Experiment ID | `C{cycle}-{NODE}-{shortname}`, shortname in lowercase letters and numbers | `C1-UW-heatpriming` |
| Folders | `data/<NODE>/<EXPERIMENT_ID>/` with `README.md`, `raw/` (what you upload; no subfolders; corrected in place when needed, git keeps every version), `processed/` (made by code) and, optionally, `size_photos/` (a few reference photos, not checked). One experiment = one folder, however many days it runs | `data/UW/C1-UW-heatpriming/raw/` |
| Resazurin files | Plate-reader files `<YYYYMMDD>_<Site>_<Stage>_<Temp>_P<##>_T<hours>.<xlsx/csv/txt>` (SOP 9.7; date = day the plate was started; `<YYYYMMDD>_plate<n>_T<hours>` also works) and `datasheet_<EXPERIMENT_ID>.xlsx` (tabs Runs, Wells, Sizes, Temperatures, Survival). Older uploads: separate `plate_metadata_`, `sizes_`, `temperature_`, `run_sheet_`, `survival_<EXPERIMENT_ID>.csv` | `20261111_VIMS_juv_36C_P03_T1.5.xlsx` |
| Other tables | `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv` (date = day collected), in dictionary column order | `samples_C1-UW-heatpriming_20271021_v1.csv` |
| File types | CSV (UTF-8) for tables; plate-reader files, the datasheet and the resazurin sheets may be `.xlsx`. Max 10 MB | |
| Empty cells | Leave a cell empty or write `NA`: both mean not measured / not applicable / not known, in every file | |
| Dates | `YYYY-MM-DD` in data tables; date-times ISO 8601 with offset (`2027-10-21T09:00:00-07:00`; sensors UTC `Z`). Every date people type (`metadata/experiments.csv`, the node files, the datasheet and file names) is `YYYYMMDD` only, which Excel doesn't rewrite; dashes are an error there (`valid_yyyymmdd()` in `oystercap.Rmd`). The code converts them to `YYYY-MM-DD` for the built tables (`as_iso_date()`) | `20271021`; `2027-10-21` in built tables |
| People | Initials, never full names | `ASH` |
| Node setup | Plate reader, usual operator, gear, site and oyster source: once per node in [`metadata/nodes/<NODE>.csv`](../metadata/nodes/), one row per period from `valid_from`. A change = a new row, never an edit | `UW.csv` |
| Codes | Only experiments, families, tags and samples have codes; never reused. See the [ID log](../metadata/ID_LOG.md). People, plate readers, gear and bags have none. Oysters in resazurin runs need no ID: each is identified by its plate and well, with its family in `family_id` | |
| Allowed values | Copied exactly from [`vocab.csv`](../metadata/vocab.csv) | `CTRL`, not `control` |
| QC flags | `1` pass · `2` not checked · `3` suspect · `4` fail · `9` missing. 3 and 4 need a reason; required values may be `NA` only when flagged 4 or 9. Flag, never delete | |
| SOP deviations | Required for every run; `none` if none | |
| Bad plate-reader file | Keep it; add `EXCLUDED` to its name | `…_T0_EXCLUDED-read-twice.txt` |
| Corrections | Fix the merged file and upload it with the same name, on a new branch; git keeps every earlier version (a file's **History** on GitHub). Note the change in the pull request and the experiment README's change log. A deleted raw file is a warning | |
| Access | Only *Shared* fields here: *Restricted* fields (storage locations, exact coordinates) stay `NA`; *Confidential* tables never appear | |
| Not on GitHub | Photos and ImageJ outlines, PDFs, notebook scans, randomization files, working spreadsheets, proprietary instrument files (Gen5 `.xpt`): on Drive, linked from the experiment README. Exception: a few size photos may go in `data/<NODE>/<EXPERIMENT_ID>/size_photos/` (SOP 11.1); `list_data_files()` skips that folder, so it is never checked, inventoried or analyzed | |

`pipeline/validate.Rmd` checks these rules on every pull request.

---

### 4.2 Map of the repository

```
predictive-phenotyping/
├── README.md                ← the front page
├── data/                    ← THE DATA: one folder per node (ARS, NOAA, TAMU, UW, VIMS, hub), then per experiment
│   └── UW/C1-UW-heatpriming/
│       ├── README.md           what the experiment is (from docs/templates/experiment_README.md)
│       ├── raw/                what was uploaded: plate-reader files + datasheet (+ other tables)
│       ├── size_photos/        optional: a few size photos for reference (not checked or analyzed)
│       └── processed/          made by the pipeline: run, read, size and result tables; don't edit
├── metadata/                ← THE RULES AND THE REGISTRIES
│   ├── ID_LOG.md               every code in use + next free codes (built automatically)
│   ├── experiments.csv         registry of experiments   ← you add a row for a new experiment
│   ├── known_warnings.csv      warnings the data manager has accepted (not shown any more)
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
│   ├── sop/                    the SOPs (resazurin_SOP.md), revised by pull request; README.md says how
│   ├── assay_preparation.md    checklist before a run: plan, reagents, instruments, templates
│   ├── resazurin_field_sheet.pdf   2-page sheet to print and fill in at the bench (source: field_sheet/)
│   ├── upload_guide.md         everything for uploaders
│   ├── technical.md            pipeline, dictionary, admin settings, this reference
│   └── templates/              datasheet_TEMPLATE.xlsx and its tabs as CSV, table templates, experiment README
├── analyses/                ← YOUR OWN ANALYSES (anyone): scripts + their results, read-only on the data
│   ├── README.md               the analysis guide
│   ├── _template/              analysis_TEMPLATE.Rmd: copy this to start
│   ├── <NODE>/<EXPERIMENT_ID>/ one experiment's extra analyses
│   └── project/<topic>/        analyses across experiments
├── pipeline/                ← THE SHARED PIPELINE (data manager): checks, processing, reports for every experiment
│   ├── validate.Rmd, experiment_report.Rmd, id_log.Rmd, oystercap.Rmd
│   ├── resazurin/              build, normalize, features, analyze, predict + tests
│   └── tools/                  data dictionary builder, template maker
└── .github/                 ← the automatic checks, the report workflow, the pull request form
```

### 4.3 The tables

| Table | Where | One row per | Links to |
|---|---|---|---|
| `resazurin_runs` | processed (built from the datasheet's Runs tab and the node file) | assay run: SOP version, life stage, reagents and solution, plate reader and settings, incubator, randomization, operator, gear, site, oyster source (from the node file), **sop_deviations**, sign-off | `experiments` |
| `resazurin_reads` | processed (built from the plate-reader files) | plate × well × timepoint | `resazurin_runs`, `measurements` |
| `measurements` | processed (built from the Sizes tab: shell area and image; an untagged oyster's ID is its plate and well); raw when measured without a resazurin run | animal × date | |
| `samples` | raw | tissue sample | |
| `physiology` | raw | sample × assay | `samples` |
| `ring_trials` | raw (hub) | blind-coded animal × node | `resazurin_runs` |
| `resazurin_summary` | processed | animal × run: AUC, max fold change, alive after the assay | `resazurin_runs` |
| `resazurin_metabolism` | processed | sample well × timepoint: fold change, blank correction, metabolism | `resazurin_runs` |
| `resazurin_curve_features` | processed | animal × run × curve: peak, vmax, depression, trajectory … | `resazurin_runs` |

All 24 dictionary tables (sites, broodstock, families, deployment units, field survival, challenge trials, environmental time series, qPCR …) are listed in [`metadata/tables.csv`](../metadata/tables.csv), with where each belongs.

### 4.4 Results (outputs)

- **`outputs/data_reports/<NODE>/<EXPERIMENT_ID>/`** keeps **every** dated report (`data_report_<EXP>_<YYYYMMDD>.md`, with its figures in `…_files/`), so you can see what the data looked like on any date. Its `README.md` lists them, newest first. A second run on the same day replaces that day's report.
- **`outputs/analysis/<NODE>/<EXPERIMENT_ID>/`** always shows the **current** data: `tables/` (runs, per-animal data, AUC by group, AUC by survival, ANOVA, pairwise tests, curve features, trajectory classes, QC flags) and `figures/` (raw fluorescence per run date, well temperatures over time against their targets, curves, AUC by group and plate). Replaced on every run.
- **`outputs/analysis/project/resazurin/`**: family statistics and phenotype prediction across experiments.
- All are updated by the *Experiment reports* workflow on pull requests that add data, or by knitting `pipeline/experiment_report.Rmd`. `outputs/html/` (knitted notebooks) isn't committed.

---
