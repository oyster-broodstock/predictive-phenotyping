# data/

> **MOCK DATA.** Every file in this directory is synthetic. The files were generated on 2026-11-11 and restructured on 2026-11-24 to exercise the folder layout,
> file naming and validator before real Cycle 1 data exist. The values are plausible but meaningless, so do not analyze or cite them.
> When real submissions arrive, add them as new experiments. Mock rows carry `notes = MOCK DATA` so stragglers are easy to find.

**How to add data:** [upload guide](../docs/upload_guide.md) · **How to name files and add metadata:** [naming and metadata guide](../docs/naming_and_metadata.md) · **New to GitHub:** [GitHub in plain English](../docs/github_basics.md)

**Scope:** resazurin metabolic phenotyping (run metadata, raw plate reads, derived AUC summaries), size measurements, tissue samples, physiology assays and inter-node ring trials.

## Layout

```
data/
  <NODE>/                         ARS, NOAA, TAMU, UW, VIMS, or hub (cross-node)
    README.md                     list of the node's experiments
    <EXPERIMENT_ID>/              e.g. C1-UW-rzpilot  - one experiment = one package = one pull request
      README.md                   purpose, design, SOP version, deviations, flags, Drive link
      raw/                        files exactly as submitted; never edited after merge
        <YYYYMMDD>/               one folder per day of data, e.g. raw/20261125/
          *.csv                   standard tables: {table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv
          *.xlsx, *.txt, ...      plate-reader exports and the plate layout from that day
      processed/                  outputs of versioned code (record pipeline_version); regenerate, don't hand-edit
      design_<EXPERIMENT_ID>.csv  optional: each animal's groups, used by code/experiment_report.Rmd
```

Results for each experiment (statistics tables, figures and a dated data report) are in [`outputs/`](../outputs/README.md), in folders that mirror these.

**Dated raw folders.** Everything from one day goes in its own folder under `raw/`, named `YYYYMMDD` (usually the day the plates were read or the data were exported). This keeps an experiment with many runs from piling hundreds of files into one folder. A run belongs in exactly one dated folder. The code reads every dated folder of an experiment together, so splitting by day never splits the analysis.

**Experiment ID:** `C{cycle}-{NODE}-{shortname}`, where the shortname is lowercase letters and digits only, e.g. `C1-VIMS-heatpriming`. Every experiment must be registered in [`metadata/experiments.csv`](../metadata/experiments.csv) before its data are merged.

**File name:** `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, where the date is the name of the dated folder the file sits in. For example: `raw/20271101/resazurin_reads_C1-UW-rzpilot_20271101_v1.csv`.

| table | folder | one row per | links to |
|---|---|---|---|
| `resazurin_runs` | raw/&lt;date&gt; | assay run (protocol, reagent lot, instrument, settings, **sop_deviations**) | `experiments`, `operators`, `instruments` |
| `resazurin_reads` | raw/&lt;date&gt; | plate x well x timepoint (written by `code/resazurin/ingest.Rmd`) | `resazurin_runs.run_id`, `units`, `measurements` |
| `measurements` | raw/&lt;date&gt; | animal (or unit) x date | `units`, `operators` |
| `samples` | raw/&lt;date&gt; | tissue sample | `units` |
| `physiology` | raw/&lt;date&gt; | sample x assay | `samples.sample_id` |
| `ring_trials` | raw/&lt;date&gt; (hub) | blind-coded animal x node | `resazurin_runs.run_id` |
| `resazurin_summary` | processed | animal x run (AUC, max fold change) | `resazurin_runs.run_id` |
| `resazurin_metabolism` | processed | sample well x timepoint (fold change, blank correction, metabolism) | `resazurin_runs.run_id` |
| `resazurin_curve_features` | processed | animal x run x curve (peak, vmax, depression, trajectory ...) | `resazurin_runs.run_id` |

All 24 dictionary tables (sites, broodstock, families, deployment_units, field_survival, challenge trials, env_timeseries, qPCR, ...) are listed in [`metadata/tables.csv`](../metadata/tables.csv) with where they belong. Processed tables are written only by [`code/resazurin/process.Rmd`](../docs/resazurin_pipeline.md).

The full field definitions are in [`metadata/data_dictionary.csv`](../metadata/data_dictionary.csv), built from the EC-reviewed Data Dictionary v0.1 workbook plus proposed amendments (see [`metadata/README.md`](../metadata/README.md)). The allowed values are in [`metadata/vocab.csv`](../metadata/vocab.csv).

## Rules

- **UTF-8 CSV**, one header row with the exact dictionary field names, in dictionary order. Start from `docs/templates/<table>_TEMPLATE.csv` (generated from the dictionary).
- **`NA`** for not measured or not applicable. Blank cells are invalid. A required value may be `NA` only when the record is flagged 4 (fail) or 9 (missing).
- **Dates** are `YYYY-MM-DD`. Datetimes are ISO 8601 with an offset (`2027-10-21T09:00:00-07:00`), and sensor datetimes are UTC (`Z`).
- **Raw files are write-once.** A correction is a new complete file `_v{n+1}` in the same dated folder, and the old version stays. Code always uses the highest version.
- **Flag, never delete.** Use `qc_flag`: 1 pass, 2 not evaluated, 3 suspect, 4 fail, 9 missing. Flags 3 and 4 must be explained in `notes`.
- **SOP deviations are required metadata.** `sop_deviations` lists every departure, or says exactly `none`.
- **Access tiers.** Only *Shared* fields belong here. *Restricted* fields (e.g. `storage_location`, exact coordinates) are left `NA`, and *Confidential* tables never appear.
- **Tables are CSV.** The only other files allowed are plate-reader exports and layouts (`.txt`, `.csv`, `.tsv`, `.xlsx`, `.xls`, up to 10 MB each) inside a dated raw folder, next to the tables made from them. Images, PDFs, notebook scans and working spreadsheets go on Drive, and the experiment README links to them.

`code/validate.Rmd` checks every rule above automatically on each pull request.

## Reading the data in R

```r
source(knitr::purl("code/oystercap.Rmd", output = tempfile(), quiet = TRUE))
reads <- load_table("resazurin_reads")              # all nodes, latest versions, typed columns
runs  <- load_table("resazurin_runs")
summ  <- load_table("resazurin_summary", nodes = c("UW", "NOAA"))
```
