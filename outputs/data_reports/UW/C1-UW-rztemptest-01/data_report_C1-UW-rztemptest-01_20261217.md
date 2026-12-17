# Data report: C1-UW-rztemptest-01

2026-12-17 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · commit b53c192

**C1-UW-rztemptest-01** (UW node) has 7 raw file(s). Validation: **4 error(s)**, 0 warning(s) for this experiment.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rztemptest-01 |
| node | UW |
| cycle | C1 |
| title | protocol test |
| assays | resazurin_runs;resazurin_reads;measurements |
| start_date | 2026-12-10 |
| end_date | 2026-12-10 |
| status | complete |
| contact_operator_id | ERL |
| drive_folder | NA |
| notes | protocol run through |

Experiment README: [README.md](../../../../data/UW/C1-UW-rztemptest-01/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | sizes_C1-UW-rztemptest-01.csv, temperatures_C1-UW-rztemptest-01.csv | 5 |

_None._

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| ERROR | data/UW/C1-UW-rztemptest-01 |  |  | Experiment folder must be named C{cycle}-{NODE}-{shortname} (shortname: lowercase letters/digits) |
| ERROR | data/UW/C1-UW-rztemptest-01/raw |  |  | Plate-reader files but no datasheet. Add datasheet_C1-UW-rztemptest-01.xlsx (template: docs/templates/datasheet_TEMPLATE.xlsx) |
| ERROR | data/UW/C1-UW-rztemptest-01/raw/runs_C1-UW-rztemptest-01.csv |  |  | Plate-reader file without a timepoint at the end of its name. Name exports like 20261111_VIMS_juv_36C_P03_T1.5.xlsx or 20271021_plate1_T0.txt (or move a stray file to Drive) |
| ERROR | data/UW/C1-UW-rztemptest-01/raw/wells_C1-UW-rztemptest-01.csv |  |  | Plate-reader file without a timepoint at the end of its name. Name exports like 20261111_VIMS_juv_36C_P03_T1.5.xlsx or 20271021_plate1_T0.txt (or move a stray file to Drive) |

## Incubation temperatures

_No temperatures yet. Fill in the Temperatures tab of the datasheet: the temperature in a sentinel well or blank at every read of every plate._

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rztemptest-01/](../../../../outputs/analysis/UW/C1-UW-rztemptest-01/README.md).


## Data files used


