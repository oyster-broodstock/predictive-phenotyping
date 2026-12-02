# Data report: C1-UW-rzpilot

2026-12-01 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0

**C1-UW-rzpilot** (UW node) has 1 dated raw folder(s) (20271101) with 1 resazurin run(s), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.03907, p = 0.846.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rzpilot |
| node | UW |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary;samples;physiology |
| start_date | 2027-10-21 |
| end_date | 2027-10-21 |
| status | complete |
| contact_operator_id | UW-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/UW/C1-UW-rzpilot/README.md)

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
| physiology | raw | 20271101 | 36 | 1: 36 |
| resazurin_reads | raw | 20271101 | 120 | 1: 120 |
| resazurin_runs | raw | 20271101 | 1 | 1: 1 |
| samples | raw | 20271101 | 12 |  |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | folder | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20271021-01 | raw/20271101/ | 2027-10-21 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | UW-OP04 | UW-PR01 | 1 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20271021-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzpilot_20271101.png](data_report_C1-UW-rzpilot_20261201_files/raw_rfu_by_plate_C1-UW-rzpilot_20271101.png)

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261201_files/curves_mean_by_group_C1-UW-rzpilot.png)

![auc_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261201_files/auc_by_group_C1-UW-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL | 10 | 0.02538 | 0.003767 | 0.001191 | 0.02716 | 0.01749 | 0.02836 |
| group | priming_treatment IMM-PIC-VIB | 10 | 0.02489 | 0.007006 | 0.002215 | 0.02466 | 0.01519 | 0.03429 |

### ANOVA

Model: `y ~ priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000001236 | 0.000001236 | 0.03907 | 0.846 |
|  | Residuals | 18 | 0.0005694 | 0.00003163 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | -0.0004972 | 0.846 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rzpilot/](../../../../outputs/analysis/UW/C1-UW-rzpilot/README.md).

- [runs_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/runs_C1-UW-rzpilot.csv)
- [analysis_data_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/analysis_data_C1-UW-rzpilot.csv)
- [auc_by_group_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/auc_by_group_C1-UW-rzpilot.csv)
- [curve_features_by_group_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/curve_features_by_group_C1-UW-rzpilot.csv)
- [trajectory_classes_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/trajectory_classes_C1-UW-rzpilot.csv)
- [anova_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/anova_C1-UW-rzpilot.csv)
- [pairwise_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/pairwise_C1-UW-rzpilot.csv)
- [raw_rfu_by_plate_C1-UW-rzpilot_20271101.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/raw/20271101/raw_rfu_by_plate_C1-UW-rzpilot_20271101.png)
- [curves_individual_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/curves_individual_C1-UW-rzpilot.png)
- [curves_mean_by_group_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/curves_mean_by_group_C1-UW-rzpilot.png)
- [auc_by_group_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/auc_by_group_C1-UW-rzpilot.png)
- [auc_by_plate_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/auc_by_plate_C1-UW-rzpilot.png)

## Data files used

- [data/UW/C1-UW-rzpilot/processed/resazurin_curve_features_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_curve_features_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_metabolism_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_metabolism_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_summary_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_summary_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/20271101/measurements_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/20271101/measurements_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/20271101/physiology_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/20271101/physiology_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/20271101/resazurin_reads_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/20271101/resazurin_reads_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/20271101/resazurin_runs_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/20271101/resazurin_runs_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/20271101/samples_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/20271101/samples_C1-UW-rzpilot_20271101_v1.csv)

