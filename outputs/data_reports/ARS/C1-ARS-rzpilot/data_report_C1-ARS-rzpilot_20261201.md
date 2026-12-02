# Data report: C1-ARS-rzpilot

2026-12-01 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0

**C1-ARS-rzpilot** (ARS node) has 1 dated raw folder(s) (20271101) with 1 resazurin run(s), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.1817, p = 0.675.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-ARS-rzpilot |
| node | ARS |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary |
| start_date | 2027-10-22 |
| end_date | 2027-10-22 |
| status | complete |
| contact_operator_id | ARS-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/ARS/C1-ARS-rzpilot/README.md)

## Data in the repo

| folder | tables | exports_and_other_files |
|---|---|---|
| raw/20271101/ | measurements, resazurin_reads, resazurin_runs | 0 |
| processed/ | resazurin_curve_features, resazurin_metabolism, resazurin_summary | 0 |

| table | stage | folders | rows | qc_flags |
|---|---|---|---|---|
| resazurin_curve_features | processed | processed | 40 | 1: 40 |
| resazurin_metabolism | processed | processed | 100 | 1: 100 |
| resazurin_summary | processed | processed | 20 | 1: 20 |
| measurements | raw | 20271101 | 20 | 1: 20 |
| resazurin_reads | raw | 20271101 | 120 | 1: 120 |
| resazurin_runs | raw | 20271101 | 1 | 1: 1 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | folder | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ARS-RZ-20271022-01 | raw/20271101/ | 2027-10-22 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | ARS-OP04 | ARS-PR01 | 1 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| ARS-RZ-20271022-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-ARS-rzpilot_20271101.png](data_report_C1-ARS-rzpilot_20261201_files/raw_rfu_by_plate_C1-ARS-rzpilot_20271101.png)

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261201_files/curves_mean_by_group_C1-ARS-rzpilot.png)

![auc_by_group_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261201_files/auc_by_group_C1-ARS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL | 10 | 0.02391 | 0.006369 | 0.002014 | 0.02455 | 0.01675 | 0.03575 |
| group | priming_treatment IMM-PIC-VIB | 10 | 0.02531 | 0.008218 | 0.002599 | 0.0271 | 0.01014 | 0.03876 |

### ANOVA

Model: `y ~ priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000009822 | 0.000009822 | 0.1817 | 0.675 |
|  | Residuals | 18 | 0.0009729 | 0.00005405 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | 0.001402 | 0.675 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/ARS/C1-ARS-rzpilot/](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/README.md).

- [runs_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/runs_C1-ARS-rzpilot.csv)
- [analysis_data_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/analysis_data_C1-ARS-rzpilot.csv)
- [auc_by_group_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/auc_by_group_C1-ARS-rzpilot.csv)
- [curve_features_by_group_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/curve_features_by_group_C1-ARS-rzpilot.csv)
- [trajectory_classes_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/trajectory_classes_C1-ARS-rzpilot.csv)
- [anova_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/anova_C1-ARS-rzpilot.csv)
- [pairwise_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/pairwise_C1-ARS-rzpilot.csv)
- [raw_rfu_by_plate_C1-ARS-rzpilot_20271101.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/raw/20271101/raw_rfu_by_plate_C1-ARS-rzpilot_20271101.png)
- [curves_individual_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/curves_individual_C1-ARS-rzpilot.png)
- [curves_mean_by_group_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/curves_mean_by_group_C1-ARS-rzpilot.png)
- [auc_by_group_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/auc_by_group_C1-ARS-rzpilot.png)
- [auc_by_plate_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/auc_by_plate_C1-ARS-rzpilot.png)

## Data files used

- [data/ARS/C1-ARS-rzpilot/processed/resazurin_curve_features_C1-ARS-rzpilot_20271101_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_curve_features_C1-ARS-rzpilot_20271101_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_metabolism_C1-ARS-rzpilot_20271101_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_metabolism_C1-ARS-rzpilot_20271101_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_summary_C1-ARS-rzpilot_20271101_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_summary_C1-ARS-rzpilot_20271101_v1.csv)
- [data/ARS/C1-ARS-rzpilot/raw/20271101/measurements_C1-ARS-rzpilot_20271101_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/raw/20271101/measurements_C1-ARS-rzpilot_20271101_v1.csv)
- [data/ARS/C1-ARS-rzpilot/raw/20271101/resazurin_reads_C1-ARS-rzpilot_20271101_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/raw/20271101/resazurin_reads_C1-ARS-rzpilot_20271101_v1.csv)
- [data/ARS/C1-ARS-rzpilot/raw/20271101/resazurin_runs_C1-ARS-rzpilot_20271101_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/raw/20271101/resazurin_runs_C1-ARS-rzpilot_20271101_v1.csv)

