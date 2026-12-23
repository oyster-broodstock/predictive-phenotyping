# Data report: C1-UW-rztemptesterl

2026-12-23 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 3757dcc + uncommitted changes

**C1-UW-rztemptesterl** (UW node) has 6 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20261210), 1 plate(s) and 11 animal(s) analysed. Validation: **0 error(s)**, 1 warning(s) for this experiment.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rztemptesterl |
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

Experiment README: [README.md](../../../../data/UW/C1-UW-rztemptesterl/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | runs_C1-UW-rztemptesterl.csv, sizes_C1-UW-rztemptesterl.csv, wells_C1-UW-rztemptesterl.csv | 3 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 11 | 1: 11 |
| resazurin_curve_features | processed | 22 | 1: 22 |
| resazurin_metabolism | processed | 22 | 1: 22 |
| resazurin_reads | processed | 24 | 1: 24 |
| resazurin_runs | processed | 1 | 2: 1 |
| resazurin_summary | processed | 11 | 1: 11 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/UW/C1-UW-rztemptesterl/processed/resazurin_runs_C1-UW-rztemptesterl_20261210_v1.csv | 2 | excitation_nm | Differs from the expected value 530 in the SOP |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261210-01 | 2026-12-10 | 36 | 12_well | 1 | 0, 0.5 | 11 | 1 | 0 | ERL | Agilent BioTek Synergy HTX | NA | NA | NA | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20261210-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rztemptesterl_20261210.png](data_report_C1-UW-rztemptesterl_20261223_files/raw_rfu_by_plate_C1-UW-rztemptesterl_20261210.png)

## Incubation temperatures

_No temperatures yet. Fill in the Temperatures tab of the datasheet: the temperature in a sentinel well or blank at every read of every plate._

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 11 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-UW-rztemptesterl.png](data_report_C1-UW-rztemptesterl_20261223_files/curves_mean_by_group_C1-UW-rztemptesterl.png)

![auc_by_group_C1-UW-rztemptesterl.png](data_report_C1-UW-rztemptesterl_20261223_files/auc_by_group_C1-UW-rztemptesterl.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | all animals | 11 | 0.00214 | 0.001832 | 0.0005525 | 0.001434 | 0.0002614 | 0.006722 |

_No ANOVA: the data have no group factor with two or more levels (add a treatment column to the plate metadata sheet to define groups)._

### Resazurin SOP checks

- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rztemptesterl/](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/README.md).

- [runs_C1-UW-rztemptesterl.csv](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/tables/runs_C1-UW-rztemptesterl.csv)
- [analysis_data_C1-UW-rztemptesterl.csv](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/tables/analysis_data_C1-UW-rztemptesterl.csv)
- [auc_by_group_C1-UW-rztemptesterl.csv](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/tables/auc_by_group_C1-UW-rztemptesterl.csv)
- [curve_features_by_group_C1-UW-rztemptesterl.csv](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/tables/curve_features_by_group_C1-UW-rztemptesterl.csv)
- [trajectory_classes_C1-UW-rztemptesterl.csv](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/tables/trajectory_classes_C1-UW-rztemptesterl.csv)
- [raw_rfu_by_plate_C1-UW-rztemptesterl_20261210.png](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/figures/raw_rfu_by_plate_C1-UW-rztemptesterl_20261210.png)
- [curves_individual_C1-UW-rztemptesterl.png](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/figures/curves_individual_C1-UW-rztemptesterl.png)
- [curves_mean_by_group_C1-UW-rztemptesterl.png](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/figures/curves_mean_by_group_C1-UW-rztemptesterl.png)
- [auc_by_group_C1-UW-rztemptesterl.png](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/figures/auc_by_group_C1-UW-rztemptesterl.png)
- [auc_by_plate_C1-UW-rztemptesterl.png](../../../../outputs/analysis/UW/C1-UW-rztemptesterl/figures/auc_by_plate_C1-UW-rztemptesterl.png)

## Data files used

- [data/UW/C1-UW-rztemptesterl/processed/measurements_C1-UW-rztemptesterl_20261210_v1.csv](../../../../data/UW/C1-UW-rztemptesterl/processed/measurements_C1-UW-rztemptesterl_20261210_v1.csv)
- [data/UW/C1-UW-rztemptesterl/processed/resazurin_curve_features_C1-UW-rztemptesterl_20261210_v1.csv](../../../../data/UW/C1-UW-rztemptesterl/processed/resazurin_curve_features_C1-UW-rztemptesterl_20261210_v1.csv)
- [data/UW/C1-UW-rztemptesterl/processed/resazurin_metabolism_C1-UW-rztemptesterl_20261210_v1.csv](../../../../data/UW/C1-UW-rztemptesterl/processed/resazurin_metabolism_C1-UW-rztemptesterl_20261210_v1.csv)
- [data/UW/C1-UW-rztemptesterl/processed/resazurin_reads_C1-UW-rztemptesterl_20261210_v1.csv](../../../../data/UW/C1-UW-rztemptesterl/processed/resazurin_reads_C1-UW-rztemptesterl_20261210_v1.csv)
- [data/UW/C1-UW-rztemptesterl/processed/resazurin_runs_C1-UW-rztemptesterl_20261210_v1.csv](../../../../data/UW/C1-UW-rztemptesterl/processed/resazurin_runs_C1-UW-rztemptesterl_20261210_v1.csv)
- [data/UW/C1-UW-rztemptesterl/processed/resazurin_summary_C1-UW-rztemptesterl_20261210_v1.csv](../../../../data/UW/C1-UW-rztemptesterl/processed/resazurin_summary_C1-UW-rztemptesterl_20261210_v1.csv)

