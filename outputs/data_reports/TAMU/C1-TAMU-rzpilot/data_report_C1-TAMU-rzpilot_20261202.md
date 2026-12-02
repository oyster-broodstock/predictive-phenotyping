# Data report: C1-TAMU-rzpilot

2026-12-02 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0a89534

**C1-TAMU-rzpilot** (TAMU node) has 8 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271019), 1 plate(s) and 19 animal(s) analysed. Validation: **0 error(s)**, 2 warning(s) for this experiment. ANOVA on AUC (metabolism): treatment F = 0.1606, p = 0.694.

> **Note:** 1 plate/timepoint(s) averaged more than 2 °C from their target incubation temperature (see Incubation temperatures).

## Experiment

| field | value |
|---|---|
| experiment_id | C1-TAMU-rzpilot |
| node | TAMU |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary |
| start_date | 10/19/27 |
| end_date | 10/19/27 |
| status | complete |
| contact_operator_id | TAMU-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/TAMU/C1-TAMU-rzpilot/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-TAMU-rzpilot.csv, sizes_C1-TAMU-rzpilot.csv, temperature_C1-TAMU-rzpilot.csv | 5 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 20 | 1: 19, 4: 1 |
| resazurin_curve_features | processed | 40 | 1: 38, 4: 2 |
| resazurin_metabolism | processed | 100 | 1: 95, 4: 5 |
| resazurin_reads | processed | 120 | 1: 120 |
| resazurin_runs | processed | 1 | 2: 1 |
| resazurin_summary | processed | 20 | 1: 19, 4: 1 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/TAMU/C1-TAMU-rzpilot/processed/resazurin_runs_C1-TAMU-rzpilot_20271019_v1.csv | 2 | run_date | run_date is outside the experiment's start/end dates in metadata/experiments.csv |
| WARNING | data/TAMU/C1-TAMU-rzpilot/raw/temperature_C1-TAMU-rzpilot.csv |  |  | 1 plate/timepoint(s) averaged more than 2 °C from their target temperature: 20271019 1 T3 22.5 °C (target 20) |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TAMU-RZ-20271019-01 | 2027-10-19 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | TAMU-OP04 | TAMU-PR01 | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| TAMU-RZ-20271019-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-TAMU-rzpilot_20271019.png](data_report_C1-TAMU-rzpilot_20261202_files/raw_rfu_by_plate_C1-TAMU-rzpilot_20271019.png)

## Incubation temperatures

From the temperature log: 19 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261202_files/temperature_by_run_C1-TAMU-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| TAMU-RZ-20271019-01 | 1 | 5 | 19 | 20 | 20.25 | 19.3 to 22.6 | 2.53 | check |

Plate/timepoints to check:

| run | date | plate | timepoint_h | n | mean | sd | min | max | target_c | deviation_c | check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TAMU-RZ-20271019-01 | 20271019 | plate1 | 3 | 3 | 22.53 | 0.12 | 22.4 | 22.6 | 20 | 2.53 | off by > 2 °C |

Every plate and timepoint: [temperature_summary_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/temperature_summary_C1-TAMU-rzpilot.csv).

## Quality control

9 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/qc_flagged_C1-TAMU-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| measurements | 4 | MOCK DATA; shell broken during handling, weight unusable | 1 |
| resazurin_metabolism | 4 | see resazurin_summary for this animal | 5 |
| resazurin_curve_features | 4 | size measurement C1-TAMU-GULF-P02-U008-20271019-01 flagged 4 | 2 |
| resazurin_summary | 4 | size measurement C1-TAMU-GULF-P02-U008-20271019-01 flagged 4 | 1 |

## Results

Each animal's AUC of `metabolism`. 19 animal(s) analysed; 1 left out because they are flagged 4 or 9 or have no AUC. Groups: `treatment`, `priming_treatment`.

![curves_mean_by_group_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261202_files/curves_mean_by_group_C1-TAMU-rzpilot.png)

![auc_by_group_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261202_files/auc_by_group_C1-TAMU-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | treatment CTRL · priming_treatment CTRL | 10 | 0.02558 | 0.005896 | 0.001865 | 0.02478 | 0.01755 | 0.03543 |
| group | treatment LOWSAL · priming_treatment LOWSAL | 9 | 0.02441 | 0.006845 | 0.002282 | 0.02454 | 0.01328 | 0.03276 |
| treatment | CTRL | 10 | 0.02558 | 0.005896 | 0.001865 | 0.02478 | 0.01755 | 0.03543 |
| treatment | LOWSAL | 9 | 0.02441 | 0.006845 | 0.002282 | 0.02454 | 0.01328 | 0.03276 |
| priming_treatment | CTRL | 10 | 0.02558 | 0.005896 | 0.001865 | 0.02478 | 0.01755 | 0.03543 |
| priming_treatment | LOWSAL | 9 | 0.02441 | 0.006845 | 0.002282 | 0.02454 | 0.01328 | 0.03276 |

### ANOVA

Model: `y ~ treatment * priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | treatment | 1 | 0.000006497 | 0.000006497 | 0.1606 | 0.694 |
|  | Residuals | 17 | 0.0006877 | 0.00004045 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| treatment | LOWSAL | CTRL | -0.001171 | 0.694 |
| priming_treatment | LOWSAL | CTRL | -0.001171 | 0.694 |
| group | treatment LOWSAL · priming_treatment LOWSAL | treatment CTRL · priming_treatment CTRL | -0.001171 | 0.694 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/TAMU/C1-TAMU-rzpilot/](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/README.md).

- [qc_flagged_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/qc_flagged_C1-TAMU-rzpilot.csv)
- [runs_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/runs_C1-TAMU-rzpilot.csv)
- [analysis_data_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/analysis_data_C1-TAMU-rzpilot.csv)
- [auc_by_group_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/auc_by_group_C1-TAMU-rzpilot.csv)
- [curve_features_by_group_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/curve_features_by_group_C1-TAMU-rzpilot.csv)
- [trajectory_classes_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/trajectory_classes_C1-TAMU-rzpilot.csv)
- [anova_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/anova_C1-TAMU-rzpilot.csv)
- [pairwise_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/pairwise_C1-TAMU-rzpilot.csv)
- [temperature_readings_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/temperature_readings_C1-TAMU-rzpilot.csv)
- [temperature_summary_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/temperature_summary_C1-TAMU-rzpilot.csv)
- [raw_rfu_by_plate_C1-TAMU-rzpilot_20271019.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/raw_rfu_by_plate_C1-TAMU-rzpilot_20271019.png)
- [curves_individual_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/curves_individual_C1-TAMU-rzpilot.png)
- [curves_mean_by_group_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/curves_mean_by_group_C1-TAMU-rzpilot.png)
- [auc_by_group_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/auc_by_group_C1-TAMU-rzpilot.png)
- [auc_by_plate_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/auc_by_plate_C1-TAMU-rzpilot.png)
- [temperature_by_run_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/temperature_by_run_C1-TAMU-rzpilot.png)

## Data files used

- [data/TAMU/C1-TAMU-rzpilot/processed/measurements_C1-TAMU-rzpilot_20271019_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/measurements_C1-TAMU-rzpilot_20271019_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_curve_features_C1-TAMU-rzpilot_20271019_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_curve_features_C1-TAMU-rzpilot_20271019_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_metabolism_C1-TAMU-rzpilot_20271019_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_metabolism_C1-TAMU-rzpilot_20271019_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_reads_C1-TAMU-rzpilot_20271019_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_reads_C1-TAMU-rzpilot_20271019_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_runs_C1-TAMU-rzpilot_20271019_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_runs_C1-TAMU-rzpilot_20271019_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_summary_C1-TAMU-rzpilot_20271019_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_summary_C1-TAMU-rzpilot_20271019_v1.csv)

