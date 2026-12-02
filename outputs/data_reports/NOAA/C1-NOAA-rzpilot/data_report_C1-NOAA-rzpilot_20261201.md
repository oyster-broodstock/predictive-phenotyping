# Data report: C1-NOAA-rzpilot

2026-12-01 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0

**C1-NOAA-rzpilot** (NOAA node) has 1 dated raw folder(s) (20271101) with 1 resazurin run(s), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.9267, p = 0.348.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-NOAA-rzpilot |
| node | NOAA |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary;samples;physiology |
| start_date | 2027-10-22 |
| end_date | 2027-10-22 |
| status | complete |
| contact_operator_id | NOAA-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/NOAA/C1-NOAA-rzpilot/README.md)

## Data in the repo

| folder | tables | exports_and_other_files |
|---|---|---|
| raw/20271101/ | measurements, physiology, resazurin_reads, resazurin_runs, samples | 0 |
| processed/ | resazurin_curve_features, resazurin_metabolism, resazurin_summary | 0 |

| table | stage | folders | rows | qc_flags |
|---|---|---|---|---|
| resazurin_curve_features | processed | processed | 40 | 1: 40 |
| resazurin_metabolism | processed | processed | 100 | 1: 100 |
| resazurin_summary | processed | processed | 20 | 1: 20 |
| measurements | raw | 20271101 | 20 | 1: 20 |
| physiology | raw | 20271101 | 36 | 1: 35, 4: 1 |
| resazurin_reads | raw | 20271101 | 120 | 1: 120 |
| resazurin_runs | raw | 20271101 | 1 | 1: 1 |
| samples | raw | 20271101 | 12 |  |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | folder | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NOAA-RZ-20271022-01 | raw/20271101/ | 2027-10-22 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NOAA-OP04 | NOAA-PR01 | 1 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| NOAA-RZ-20271022-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-NOAA-rzpilot_20271101.png](data_report_C1-NOAA-rzpilot_20261201_files/raw_rfu_by_plate_C1-NOAA-rzpilot_20271101.png)

## Quality control

1 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/qc_flagged_C1-NOAA-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| physiology | 4 | MOCK DATA; standard curve failed, value unusable | 1 |

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-NOAA-rzpilot.png](data_report_C1-NOAA-rzpilot_20261201_files/curves_mean_by_group_C1-NOAA-rzpilot.png)

![auc_by_group_C1-NOAA-rzpilot.png](data_report_C1-NOAA-rzpilot_20261201_files/auc_by_group_C1-NOAA-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL | 10 | 0.02374 | 0.004204 | 0.001329 | 0.02482 | 0.01324 | 0.02857 |
| group | priming_treatment IMM-PIC-VIB | 10 | 0.02634 | 0.007436 | 0.002351 | 0.0271 | 0.01375 | 0.03643 |

### ANOVA

Model: `y ~ priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.00003381 | 0.00003381 | 0.9267 | 0.348 |
|  | Residuals | 18 | 0.0006567 | 0.00003648 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | 0.0026 | 0.348 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/NOAA/C1-NOAA-rzpilot/](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/README.md).

- [qc_flagged_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/qc_flagged_C1-NOAA-rzpilot.csv)
- [runs_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/runs_C1-NOAA-rzpilot.csv)
- [analysis_data_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/analysis_data_C1-NOAA-rzpilot.csv)
- [auc_by_group_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/auc_by_group_C1-NOAA-rzpilot.csv)
- [curve_features_by_group_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/curve_features_by_group_C1-NOAA-rzpilot.csv)
- [trajectory_classes_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/trajectory_classes_C1-NOAA-rzpilot.csv)
- [anova_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/anova_C1-NOAA-rzpilot.csv)
- [pairwise_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/pairwise_C1-NOAA-rzpilot.csv)
- [raw_rfu_by_plate_C1-NOAA-rzpilot_20271101.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/raw/20271101/raw_rfu_by_plate_C1-NOAA-rzpilot_20271101.png)
- [curves_individual_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/curves_individual_C1-NOAA-rzpilot.png)
- [curves_mean_by_group_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/curves_mean_by_group_C1-NOAA-rzpilot.png)
- [auc_by_group_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/auc_by_group_C1-NOAA-rzpilot.png)
- [auc_by_plate_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/auc_by_plate_C1-NOAA-rzpilot.png)

## Data files used

- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_curve_features_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_curve_features_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_metabolism_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_metabolism_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_summary_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_summary_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/20271101/measurements_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/20271101/measurements_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/20271101/physiology_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/20271101/physiology_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/20271101/resazurin_reads_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/20271101/resazurin_reads_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/20271101/resazurin_runs_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/20271101/resazurin_runs_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/20271101/samples_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/20271101/samples_C1-NOAA-rzpilot_20271101_v1.csv)

