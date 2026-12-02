# Data report: C1-VIMS-rzpilot

2026-12-01 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0

**C1-VIMS-rzpilot** (VIMS node) has 1 dated raw folder(s) (20271101) with 1 resazurin run(s), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.7314, p = 0.404.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-VIMS-rzpilot |
| node | VIMS |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary |
| start_date | 2027-10-20 |
| end_date | 2027-10-20 |
| status | complete |
| contact_operator_id | VIMS-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/VIMS/C1-VIMS-rzpilot/README.md)

## Data in the repo

| folder | tables | exports_and_other_files |
|---|---|---|
| raw/20271101/ | measurements, resazurin_reads, resazurin_runs | 0 |
| processed/ | resazurin_curve_features, resazurin_metabolism, resazurin_summary | 0 |

| table | stage | folders | rows | qc_flags |
|---|---|---|---|---|
| resazurin_curve_features | processed | processed | 40 | 3: 40 |
| resazurin_metabolism | processed | processed | 100 | 3: 100 |
| resazurin_summary | processed | processed | 20 | 3: 20 |
| measurements | raw | 20271101 | 20 | 1: 19, 3: 1 |
| resazurin_reads | raw | 20271101 | 120 | 1: 120 |
| resazurin_runs | raw | 20271101 | 1 | 3: 1 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | folder | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20271020-01 | raw/20271101/ | 2027-10-20 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | VIMS-OP04 | VIMS-PR01 | 3 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| VIMS-RZ-20271020-01 | Incubator drifted to 21.4 C between 3 h and 4 h reads |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-VIMS-rzpilot_20271101.png](data_report_C1-VIMS-rzpilot_20261201_files/raw_rfu_by_plate_C1-VIMS-rzpilot_20271101.png)

## Quality control

162 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/qc_flagged_C1-VIMS-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| measurements | 3 | MOCK DATA; length re-measured, possible transcription error | 1 |
| resazurin_runs | 3 | MOCK DATA; suspect flag for SOP deviation | 1 |
| resazurin_curve_features | 3 | run flagged 3 | 38 |
| resazurin_summary | 3 | run flagged 3 | 19 |
| resazurin_curve_features | 3 | run flagged 3; size measurement C1-VIMS-ATL-HUN-U013-20271020-13 flagged 3 | 2 |
| resazurin_summary | 3 | run flagged 3; size measurement C1-VIMS-ATL-HUN-U013-20271020-13 flagged 3 | 1 |
| resazurin_metabolism | 3 | see resazurin_summary for this animal | 100 |

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261201_files/curves_mean_by_group_C1-VIMS-rzpilot.png)

![auc_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261201_files/auc_by_group_C1-VIMS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL | 10 | 0.02392 | 0.003777 | 0.001195 | 0.02429 | 0.01758 | 0.0314 |
| group | priming_treatment THERM | 10 | 0.02164 | 0.007521 | 0.002378 | 0.02099 | 0.006731 | 0.03268 |

### ANOVA

Model: `y ~ priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.00002591 | 0.00002591 | 0.7314 | 0.404 |
|  | Residuals | 18 | 0.0006376 | 0.00003542 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | THERM | CTRL | -0.002276 | 0.404 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/VIMS/C1-VIMS-rzpilot/](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/README.md).

- [qc_flagged_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/qc_flagged_C1-VIMS-rzpilot.csv)
- [runs_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/runs_C1-VIMS-rzpilot.csv)
- [analysis_data_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/analysis_data_C1-VIMS-rzpilot.csv)
- [auc_by_group_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/auc_by_group_C1-VIMS-rzpilot.csv)
- [curve_features_by_group_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/curve_features_by_group_C1-VIMS-rzpilot.csv)
- [trajectory_classes_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/trajectory_classes_C1-VIMS-rzpilot.csv)
- [anova_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/anova_C1-VIMS-rzpilot.csv)
- [pairwise_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/pairwise_C1-VIMS-rzpilot.csv)
- [raw_rfu_by_plate_C1-VIMS-rzpilot_20271101.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/raw/20271101/raw_rfu_by_plate_C1-VIMS-rzpilot_20271101.png)
- [curves_individual_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/curves_individual_C1-VIMS-rzpilot.png)
- [curves_mean_by_group_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/curves_mean_by_group_C1-VIMS-rzpilot.png)
- [auc_by_group_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/auc_by_group_C1-VIMS-rzpilot.png)
- [auc_by_plate_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/auc_by_plate_C1-VIMS-rzpilot.png)

## Data files used

- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_curve_features_C1-VIMS-rzpilot_20271101_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_curve_features_C1-VIMS-rzpilot_20271101_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_metabolism_C1-VIMS-rzpilot_20271101_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_metabolism_C1-VIMS-rzpilot_20271101_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_summary_C1-VIMS-rzpilot_20271101_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_summary_C1-VIMS-rzpilot_20271101_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/raw/20271101/measurements_C1-VIMS-rzpilot_20271101_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/raw/20271101/measurements_C1-VIMS-rzpilot_20271101_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/raw/20271101/resazurin_reads_C1-VIMS-rzpilot_20271101_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/raw/20271101/resazurin_reads_C1-VIMS-rzpilot_20271101_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/raw/20271101/resazurin_runs_C1-VIMS-rzpilot_20271101_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/raw/20271101/resazurin_runs_C1-VIMS-rzpilot_20271101_v1.csv)

