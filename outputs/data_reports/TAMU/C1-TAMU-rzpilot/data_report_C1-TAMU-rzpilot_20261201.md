# Data report: C1-TAMU-rzpilot

2026-12-01 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0

**C1-TAMU-rzpilot** (TAMU node) has 1 dated raw folder(s) (20271101) with 1 resazurin run(s), 1 plate(s) and 19 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.1606, p = 0.694.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-TAMU-rzpilot |
| node | TAMU |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary |
| start_date | 2027-10-19 |
| end_date | 2027-10-19 |
| status | complete |
| contact_operator_id | TAMU-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/TAMU/C1-TAMU-rzpilot/README.md)

## Data in the repo

| folder | tables | exports_and_other_files |
|---|---|---|
| raw/20271101/ | measurements, resazurin_reads, resazurin_runs | 0 |
| processed/ | resazurin_curve_features, resazurin_metabolism, resazurin_summary | 0 |

| table | stage | folders | rows | qc_flags |
|---|---|---|---|---|
| resazurin_curve_features | processed | processed | 40 | 1: 38, 4: 2 |
| resazurin_metabolism | processed | processed | 100 | 1: 95, 4: 5 |
| resazurin_summary | processed | processed | 20 | 1: 19, 4: 1 |
| measurements | raw | 20271101 | 20 | 1: 19, 4: 1 |
| resazurin_reads | raw | 20271101 | 120 | 1: 120 |
| resazurin_runs | raw | 20271101 | 1 | 1: 1 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | folder | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAMU-RZ-20271019-01 | raw/20271101/ | 2027-10-19 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | TAMU-OP04 | TAMU-PR01 | 1 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| TAMU-RZ-20271019-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-TAMU-rzpilot_20271101.png](data_report_C1-TAMU-rzpilot_20261201_files/raw_rfu_by_plate_C1-TAMU-rzpilot_20271101.png)

## Quality control

9 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-TAMU-rzpilot.csv](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/tables/qc_flagged_C1-TAMU-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| measurements | 4 | MOCK DATA; shell broken during handling, weight unusable | 1 |
| resazurin_metabolism | 4 | see resazurin_summary for this animal | 5 |
| resazurin_curve_features | 4 | size measurement C1-TAMU-GULF-P02-U008-20271019-08 flagged 4 | 2 |
| resazurin_summary | 4 | size measurement C1-TAMU-GULF-P02-U008-20271019-08 flagged 4 | 1 |

## Results

Each animal's AUC of `metabolism`. 19 animal(s) analysed; 1 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261201_files/curves_mean_by_group_C1-TAMU-rzpilot.png)

![auc_by_group_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261201_files/auc_by_group_C1-TAMU-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL | 10 | 0.02558 | 0.005896 | 0.001865 | 0.02478 | 0.01755 | 0.03543 |
| group | priming_treatment LOWSAL | 9 | 0.02441 | 0.006845 | 0.002282 | 0.02454 | 0.01328 | 0.03276 |

### ANOVA

Model: `y ~ priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000006497 | 0.000006497 | 0.1606 | 0.694 |
|  | Residuals | 17 | 0.0006877 | 0.00004045 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | LOWSAL | CTRL | -0.001171 | 0.694 |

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
- [raw_rfu_by_plate_C1-TAMU-rzpilot_20271101.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/raw/20271101/raw_rfu_by_plate_C1-TAMU-rzpilot_20271101.png)
- [curves_individual_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/curves_individual_C1-TAMU-rzpilot.png)
- [curves_mean_by_group_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/curves_mean_by_group_C1-TAMU-rzpilot.png)
- [auc_by_group_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/auc_by_group_C1-TAMU-rzpilot.png)
- [auc_by_plate_C1-TAMU-rzpilot.png](../../../../outputs/analysis/TAMU/C1-TAMU-rzpilot/figures/auc_by_plate_C1-TAMU-rzpilot.png)

## Data files used

- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_curve_features_C1-TAMU-rzpilot_20271101_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_curve_features_C1-TAMU-rzpilot_20271101_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_metabolism_C1-TAMU-rzpilot_20271101_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_metabolism_C1-TAMU-rzpilot_20271101_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/processed/resazurin_summary_C1-TAMU-rzpilot_20271101_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/processed/resazurin_summary_C1-TAMU-rzpilot_20271101_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/raw/20271101/measurements_C1-TAMU-rzpilot_20271101_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/raw/20271101/measurements_C1-TAMU-rzpilot_20271101_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/raw/20271101/resazurin_reads_C1-TAMU-rzpilot_20271101_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/raw/20271101/resazurin_reads_C1-TAMU-rzpilot_20271101_v1.csv)
- [data/TAMU/C1-TAMU-rzpilot/raw/20271101/resazurin_runs_C1-TAMU-rzpilot_20271101_v1.csv](../../../../data/TAMU/C1-TAMU-rzpilot/raw/20271101/resazurin_runs_C1-TAMU-rzpilot_20271101_v1.csv)

