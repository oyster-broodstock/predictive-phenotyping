# Resazurin pipeline

This pipeline takes plate-reader exports and turns them into curve characteristics and family phenotype predictions. It is written as R Markdown notebooks and is a base-R port of the RobertsLab analysis in [`sormi-assay-development/Resazurin/code`](https://github.com/RobertsLab/sormi-assay-development/tree/main/Resazurin/code) (Huffmyer et al. 2025, *From Blue to Pink*). It reproduces that analysis exactly (see [Verification](#verification)).

```
data/<NODE>/<EXP>/raw/<YYYYMMDD>/   plate-reader exports + layout.csv, one folder per day
        │  code/resazurin/ingest.Rmd      autodetect plate format, read times, ex/em, gain
        ▼
data/<NODE>/<EXP>/raw/<YYYYMMDD>/resazurin_reads_*, resazurin_runs_*      + measurements_* (sizes)
        │  code/validate.Rmd              (also runs on every pull request)
        │  code/resazurin/process.Rmd     normalize -> AUC -> curve features      (sormi 01.00 + 03.5)
        ▼
data/<NODE>/<EXP>/processed/resazurin_summary_*, resazurin_metabolism_*, resazurin_curve_features_*
        ├─ code/experiment_report.Rmd   per experiment: statistics tables, figures, dated data report
        │     ▼
        │  outputs/analysis/<NODE>/<EXP>/            tables/, figures/, raw/<YYYYMMDD>/ QC figures
        │  outputs/data_reports/<NODE>/<EXP>/        data_report_<EXP>_<YYYYMMDD>.md
        │
        └─ code/resazurin/analyze.Rmd     across experiments: family statistics + phenotype prediction (sormi 03.5 + 04)
              ▼
           outputs/analysis/project/resazurin/curve_features/, .../phenotype_prediction/
```

Everything in `outputs/` except `outputs/html/` (knitted notebooks) is committed, so the results can be read on GitHub without running any code.

## How the notebooks are organized

**Workflows** take parameters and write an HTML report. In RStudio, open the notebook, click the arrow next to **Knit**, and choose **Knit with Parameters…**. From the command line, run `rmarkdown::render()` with `params = list(...)`; relative paths are resolved against the repo folder.

| Notebook | Role |
|---|---|
| `ingest.Rmd` | Exports → raw tables |
| `process.Rmd` | Raw → processed |
| `analyze.Rmd` | Families and prediction |
| `../experiment_report.Rmd` | Per-experiment tables, figures and data report |
| `../validate.Rmd` | Data validation |

**Function libraries** are loaded by the workflows with `source_rmd()`, which runs a notebook's R chunks and skips demo chunks marked `purl = FALSE`. Knit a library on its own to read its documentation and see a small example.

| Notebook | Port of |
|---|---|
| `plate_reader.Rmd` | — |
| `layout.Rmd` | — |
| `normalize.Rmd` | sormi `01.00` |
| `features.Rmd` | sormi `03.5` |
| `predict.Rmd` | sormi `04` |
| `../oystercap.Rmd` | Shared helpers |

**Requirements.** Knitting needs R (≥ 4.1) and the `rmarkdown` package; RStudio includes pandoc. The code itself uses only base R. Reading `.xlsx` exports also needs the `readxl` package. Reports go to `outputs/html/` when rendered from the command line as shown below (`outputs/` is not committed).

## 1. Ingest: exports → raw tables

In RStudio, use **Knit with Parameters…** on `code/resazurin/ingest.Rmd`. From the command line:

```bash
Rscript -e 'rmarkdown::render("code/resazurin/ingest.Rmd", output_dir = "outputs/html", params = list(
  exports = "data/UW/C1-UW-heatpriming/raw/20271021",
  layout  = "data/UW/C1-UW-heatpriming/raw/20271021/resazurin_layout_C1-UW-heatpriming_20271021.csv",
  experiment = "C1-UW-heatpriming", run_id = "UW-RZ-20271021-01", tz = "America/Los_Angeles",
  operator_id = "UW-OP04", instrument_id = "UW-PR01", protocol_version = "1.0.0", reagent_lot = "R-27-001A",
  resazurin_ug_ml = "111", antibiotic = "none", incubation_temp_c = "20", volume_ul = "1000", sop_deviations = "none"))'
```

**Dated folders.** Put each day's exports and its layout in `data/<NODE>/<EXP>/raw/<YYYYMMDD>/` and point `exports` at that folder. Ingest reads only the files directly in it, skips anything that isn't a plate export (standard tables, the layout, a notes file, a metadata workbook), and writes its tables into the same folder with the folder's date in their names. Two runs on the same day go in the same folder; the second run is added to the same `resazurin_reads` and `resazurin_runs` files. A run already ingested into another dated folder is refused. If an export was saved twice by mistake, ingest warns about identical files; list the bad one in `exclude_files`.

The report shows the run row that was written, the first reads, and a raw-fluorescence plot per plate. In the plot, blanks are black and flagged wells are red.

**Export files.** Use one file per plate per timepoint, named `<plate>-T<hours>.<ext>`, `<YYYYMMDD>_<plate>_T<hours>.<ext>` or `<plate><number>T<hours>.<ext>`. For example, `plate-C-T0.txt`, `plate-C-T0.25.txt`, `20271021_round1_T3.txt` and `DemoPlate12T3.xlsx` are all valid. Alternatively, use one file per plate and give each well's timepoint in the layout's `timepoint` column. In that case every sample needs an `animal_id`, because a different well is read at each timepoint.

**Layout.** Start from `docs/templates/resazurin_layout_TEMPLATE.csv`. Its columns are `plate` (as in the file name), `well`, `well_type` (`sample`, `blank` or `standard`), `unit_id` and/or `animal_id`, `measurement_id`, and optionally `timepoint`, `exclude` and `exclude_reason`. RobertsLab `layout.csv` files with `plate_ID`, `plate_well`, `is_blank` and `*.group` columns are read too, but they still need a `unit_id` or `animal_id` column.

**What ingest detects for you:**

| | how |
|---|---|
| Plate format (96 / 48 / 24 / 12 / 6 well) | From the shape of the data grid: 12 / 8 / 6 / 4 / 3 columns, or the largest well for one-row-per-well tables. Checked against the file's "Plate Type" line. |
| Instrument layout | Agilent/BioTek Gen5 `Results` block; Thermo SkanIt `.xlsx` (`RFU` corner cell); any plate grid (Tecan Magellan or i-control incl. `<>` corner, Molecular Devices SoftMax Pro, BMG matrix, PerkinElmer, hand-made CSV), with tab, comma or semicolon delimiters and decimal commas; one-row-per-well tables (BMG CLARIOstar "Well / Raw Data", LIMS dumps). `.txt`, `.csv`, `.tsv`, `.xlsx`. |
| Read date/time | From the file header (or SkanIt's ISO time stamp), converted to ISO 8601 with your time zone's UTC offset. If a format carries no time, pass `start_time=YYYY-MM-DDTHH:MM`. |
| Excitation / emission / gain | From the header, e.g. `Excitation: 528/20, Emission: 590/20`, `Gain: 35`, SkanIt `Ex 530 nm, Em 590 nm` or BMG `Raw Data (530-20/590-20)`. If the exports don't record them, pass `excitation_nm`, `emission_nm` and `gain`. |
| Saturated wells | `OVRFLW`, `Overflow`, `Sat` and similar become `NA` with `qc_flag = 4`. |

Gen5 binary `.xpt` files can't be read. Export the plate as text from Gen5 first.

To check what the parser sees in a new instrument's files before ingesting, knit `code/resazurin/plate_reader.Rmd` with the `files` parameter set to the exports folder:

```bash
Rscript -e 'rmarkdown::render("code/resazurin/plate_reader.Rmd", output_dir = "outputs/html", params = list(files = "data/VIMS/C1-VIMS-rzpilot/raw/20261125"))'
```

Ingest writes `resazurin_reads_<EXP>_<date>_v1.csv` and adds a row to `resazurin_runs_<EXP>_<date>_v1.csv` in `data/<NODE>/<EXP>/raw/<date>/`. Wells left out of the layout are treated as unused and skipped. Wells marked `exclude` are kept but flagged 4. Any required run fields not supplied are reported so you can fill them in. Shell measurements go in a `measurements_*` file, made from the template, in the same dated folder. `process.Rmd` reads every dated folder of the experiment together.

## 2. Process: raw → processed

```bash
Rscript -e 'rmarkdown::render("code/resazurin/process.Rmd", output_dir = "outputs/html")'      # all experiments
Rscript -e 'rmarkdown::render("code/resazurin/process.Rmd", output_dir = "outputs/html",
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

## 3. Experiment report: tables, figures and a data report

```bash
Rscript -e 'rmarkdown::render("code/experiment_report.Rmd", output_dir = "outputs/html", params = list(experiment = "C1-VIMS-rzpilot"))'
```

This re-runs `process.Rmd` and `validate.Rmd` for the experiment, then writes:

| Where | What |
|---|---|
| `outputs/analysis/<NODE>/<EXP>/raw/<YYYYMMDD>/` | Raw fluorescence by plate, one figure per dated raw folder |
| `outputs/analysis/<NODE>/<EXP>/tables/` | `runs`, `analysis_data` (one row per animal), `auc_by_group`, `anova`, `pairwise`, `curve_features_by_group`, `trajectory_classes`, `qc_flagged` |
| `outputs/analysis/<NODE>/<EXP>/figures/` | Every animal's curve, mean ± SE by group, AUC by group, AUC by plate |
| `outputs/data_reports/<NODE>/<EXP>/data_report_<EXP>_<YYYYMMDD>.md` | A readable summary: the experiment, what data are in the repo, validation results, runs and SOP deviations, QC flags, results and links to every file. Its figures are copied into `..._files/` so an old report keeps showing the data as they were that day. |

The analysis folder is replaced on every run; data reports are kept, one per date, with a `README.md` index (newest first).

**Groups and statistics.** Groups come from the data where they vary (`incubation_temp_c` across runs, `priming_treatment` in `metadata/units.csv`) and from an optional `data/<NODE>/<EXP>/design_<EXP>.csv`. The design file's first column is `unit_id`, `animal_id`, `animal_key`, `run_id` or `plate_id`, and each other column is a group, e.g. `unit_id,tumbled`. The response is each animal's AUC (`metabolism` when every animal has a shell size, otherwise `corrected_fc`). The model is a two-way ANOVA with interaction (additive with three or more factors). When there are at least three plates with two or more animals each, plate is an error stratum, giving the split-plot ANOVA: factors that change between plates (temperature) are tested against plate-to-plate variation, factors within plates (tumbling) against animal-to-animal variation. Pairwise comparisons are Holm-adjusted t-tests.

**Automatically on pull requests.** The `Experiment reports` workflow (`.github/workflows/reports.yml`) runs this notebook for each experiment whose raw data a pull request changes, and commits the processed tables, analysis outputs and data report to the pull request. See [repo setup](repo_setup.md) for the one-time token it needs.

## 4. Analyze: families and phenotype prediction

```bash
Rscript -e 'rmarkdown::render("code/resazurin/analyze.Rmd", output_dir = "outputs/html")'   # family statistics only
Rscript -e 'rmarkdown::render("code/resazurin/analyze.Rmd", output_dir = "outputs/html",
  params = list(phenotype = "family_survival.csv", primary = "composite_score", contexts = "contexts.csv"))'   # + prediction
```

- **Family statistics** (sormi `03.5`). For each experiment, curve and feature, the model `feature ~ family` is fit with animals as the units. The output reports F, p, Kruskal-Wallis p, η², ω² and the maximum pairwise standardized difference. Features are ranked by BH-adjusted p plus η², the top five get Tukey pairwise comparisons, and trajectory classes are counted per family. Families come from `metadata/units.csv`, or from the animal ID for tagged animals.
- **Phenotype prediction** (sormi `04`). Feature means are taken per family within each context, plus a pooled "all" context. The phenotype CSV has `family_id` plus numeric phenotype columns, where higher means hardier. The steps are:
  1. Screen each feature by Spearman and Pearson correlation with the phenotype (≥ 6 families).
  2. Run leave-one-family-out cross-validation (`phenotype ~ feature`) on the top three features per context × curve.
  3. Build a **resazurin index**: the mean of sign-aligned z-scores of the four best features in the best context, itself cross-validated.

  `contexts.csv` (`experiment_id,context`) groups experiments by stress condition, for example `sw_heat` or `freshwater_rt`. Without it, each experiment is its own context. Records flagged 4 or 9 are left out.

One difference from sormi `04`: only curve features are screened. In `04`, metadata columns that happened to be numeric (`round_group`, `cup_id_group`) were screened as if they were features.

## Verification

Run these after any change to the pipeline. Each is a notebook; knit it in RStudio (the sormi tests need the `sormi` parameter), or run:

```bash
t() { Rscript -e "e <- new.env(); rmarkdown::render('code/resazurin/tests/$1.Rmd', output_dir = 'outputs/html', envir = e, params = list($2)); quit(status = as.integer(e\$fails > 0))"; }
t test_plate_reader                                      # 8 export formats, 96/48/24/12/6 wells, overflow, metadata
t test_dated_folders                                     # raw/<YYYYMMDD>/ folders: ingest, process, validate (no outside data)
git clone https://github.com/RobertsLab/sormi-assay-development /tmp/sormi
t test_sormi_regression 'sormi = "/tmp/sormi"'           # 12 experiments: corrected_fc, metabolism, AUC
t test_sormi_features   'sormi = "/tmp/sormi"'           # curve features, family stats, LOFO-CV, index
t test_end_to_end       'sormi = "/tmp/sormi"'           # real Gen5 exports -> ingest -> validate -> process
```

As of 2026-11-25 (after conversion to R Markdown), all of these match the published sormi outputs:

- **Normalization.** All 12 experiments with outputs match exactly: 96-, 24- and 12-well plates, with and without blanks.
- **Curve features.** All 1,936 curves match. The one exception is four timing values where two slopes are exactly tied, after sormi's CSV rounding, and a different one of the tied pair is picked.
- **Family statistics and prediction.** Every family statistic, correlation, cross-validation result and index value matches to within 1e-8.
- **End to end.** Ingesting the raw 33 °C exports reproduces sormi's AUCs to 4e-10.

Re-run on 2026-12-01 after raw data moved into dated folders (`raw/<YYYYMMDD>/`): all four tests above pass, the new `test_dated_folders` passes, and the end-to-end AUCs still match sormi to 4e-10.
