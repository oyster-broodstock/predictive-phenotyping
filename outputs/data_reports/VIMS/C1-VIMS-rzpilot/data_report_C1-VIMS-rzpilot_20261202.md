# Data report: C1-VIMS-rzpilot

2026-12-02 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0a89534

**C1-VIMS-rzpilot** (VIMS node) has 8 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271020), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 1 warning(s) for this experiment. ANOVA on AUC (metabolism): treatment F = 0.7314, p = 0.404.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-VIMS-rzpilot |
| node | VIMS |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary |
| start_date | 10/20/27 |
| end_date | 10/20/27 |
| status | complete |
| contact_operator_id | VIMS-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/VIMS/C1-VIMS-rzpilot/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-VIMS-rzpilot.csv, sizes_C1-VIMS-rzpilot.csv, temperature_C1-VIMS-rzpilot.csv | 5 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 20 | 1: 19, 3: 1 |
| resazurin_curve_features | processed | 40 | 3: 40 |
| resazurin_metabolism | processed | 100 | 3: 100 |
| resazurin_reads | processed | 120 | 1: 120 |
| resazurin_runs | processed | 1 | 3: 1 |
| resazurin_summary | processed | 20 | 3: 20 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/VIMS/C1-VIMS-rzpilot/processed/resazurin_runs_C1-VIMS-rzpilot_20271020_v1.csv | 2 | run_date | run_date is outside the experiment's start/end dates in metadata/experiments.csv |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20271020-01 | 2027-10-20 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | VIMS-OP04 | VIMS-PR01 | 3 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| VIMS-RZ-20271020-01 | Incubator drifted to 21.4 C between 3 h and 4 h reads |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png](data_report_C1-VIMS-rzpilot_20261202_files/raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png)

## Incubation temperatures

From the temperature log: 20 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261202_files/temperature_by_run_C1-VIMS-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20271020-01 | 1 | 5 | 20 | 20 | 20.3 | 19.5 to 21.6 | 1.46 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/temperature_summary_C1-VIMS-rzpilot.csv).

## Quality control

162 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/qc_flagged_C1-VIMS-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_runs | 3 | Incubator drifted to 21.4 C between 3 h and 4 h reads; plates: 1 = P1; built from 5 exp... | 1 |
| measurements | 3 | MOCK DATA; length re-measured, possible transcription error | 1 |
| resazurin_curve_features | 3 | run flagged 3 | 38 |
| resazurin_summary | 3 | run flagged 3 | 19 |
| resazurin_curve_features | 3 | run flagged 3; size measurement C1-VIMS-ATL-HUN-U013-20271020-01 flagged 3 | 2 |
| resazurin_summary | 3 | run flagged 3; size measurement C1-VIMS-ATL-HUN-U013-20271020-01 flagged 3 | 1 |
| resazurin_metabolism | 3 | see resazurin_summary for this animal | 100 |

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `treatment`, `priming_treatment`.

![curves_mean_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261202_files/curves_mean_by_group_C1-VIMS-rzpilot.png)

![auc_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261202_files/auc_by_group_C1-VIMS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | treatment CTRL · priming_treatment CTRL | 10 | 0.02392 | 0.003777 | 0.001195 | 0.02429 | 0.01758 | 0.0314 |
| group | treatment THERM · priming_treatment THERM | 10 | 0.02164 | 0.007521 | 0.002378 | 0.02099 | 0.006731 | 0.03268 |
| treatment | CTRL | 10 | 0.02392 | 0.003777 | 0.001195 | 0.02429 | 0.01758 | 0.0314 |
| treatment | THERM | 10 | 0.02164 | 0.007521 | 0.002378 | 0.02099 | 0.006731 | 0.03268 |
| priming_treatment | CTRL | 10 | 0.02392 | 0.003777 | 0.001195 | 0.02429 | 0.01758 | 0.0314 |
| priming_treatment | THERM | 10 | 0.02164 | 0.007521 | 0.002378 | 0.02099 | 0.006731 | 0.03268 |

### ANOVA

Model: `y ~ treatment * priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | treatment | 1 | 0.00002591 | 0.00002591 | 0.7314 | 0.404 |
|  | Residuals | 18 | 0.0006376 | 0.00003542 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| treatment | THERM | CTRL | -0.002276 | 0.404 |
| priming_treatment | THERM | CTRL | -0.002276 | 0.404 |
| group | treatment THERM · priming_treatment THERM | treatment CTRL · priming_treatment CTRL | -0.002276 | 0.404 |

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
- [temperature_readings_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/temperature_readings_C1-VIMS-rzpilot.csv)
- [temperature_summary_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/temperature_summary_C1-VIMS-rzpilot.csv)
- [raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png)
- [curves_individual_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/curves_individual_C1-VIMS-rzpilot.png)
- [curves_mean_by_group_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/curves_mean_by_group_C1-VIMS-rzpilot.png)
- [auc_by_group_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/auc_by_group_C1-VIMS-rzpilot.png)
- [auc_by_plate_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/auc_by_plate_C1-VIMS-rzpilot.png)
- [temperature_by_run_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/temperature_by_run_C1-VIMS-rzpilot.png)

## Data files used

- [data/VIMS/C1-VIMS-rzpilot/processed/measurements_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/measurements_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_curve_features_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_curve_features_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_metabolism_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_metabolism_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_reads_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_reads_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_runs_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_runs_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_summary_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_summary_C1-VIMS-rzpilot_20271020_v1.csv)

