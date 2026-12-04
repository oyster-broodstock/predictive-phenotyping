# Data report: C1-TAMU-rzpilot

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 7614136

**C1-TAMU-rzpilot** (TAMU node) has 9 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271019), 1 plate(s) and 19 animal(s) analysed. Validation: **0 error(s)**, 1 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.3251, p = 0.578; family_id F = 5.373, p = 0.009.

> **Note:** 1 plate/timepoint(s) averaged more than 2 °C from their target incubation temperature (see Incubation temperatures).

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

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-TAMU-rzpilot_v2.csv, plate_metadata_C1-TAMU-rzpilot.csv, sizes_C1-TAMU-rzpilot.csv, temperature_C1-TAMU-rzpilot.csv | 5 |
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
| WARNING | data/TAMU/C1-TAMU-rzpilot/raw/temperature_C1-TAMU-rzpilot.csv |  |  | 1 plate/timepoint(s) averaged more than 2 °C from their target temperature: 20271019 1 T3 22.5 °C (target 20) |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAMU-RZ-20271019-01 | 2027-10-19 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| TAMU-RZ-20271019-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-TAMU-rzpilot_20271019.png](data_report_C1-TAMU-rzpilot_20261204_files/raw_rfu_by_plate_C1-TAMU-rzpilot_20271019.png)

## Incubation temperatures

From the temperature log: 19 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261204_files/temperature_by_run_C1-TAMU-rzpilot.png)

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
| resazurin_curve_features | 4 | size measurement TAMU-RZ-20271019-01-P1-B2 flagged 4 | 2 |
| resazurin_summary | 4 | size measurement TAMU-RZ-20271019-01-P1-B2 flagged 4 | 1 |

## Results

Each animal's AUC of `metabolism`. 19 animal(s) analysed; 1 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261204_files/curves_mean_by_group_C1-TAMU-rzpilot.png)

![auc_by_group_C1-TAMU-rzpilot.png](data_report_C1-TAMU-rzpilot_20261204_files/auc_by_group_C1-TAMU-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | 3 | 0.02434 | 0.004815 | 0.00278 | 0.02542 | 0.01908 | 0.02853 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | 2 | 0.02134 | 0.005405 | 0.003822 | 0.02134 | 0.01752 | 0.02516 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | 3 | 0.03144 | 0.006171 | 0.003563 | 0.03459 | 0.02433 | 0.0354 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | 2 | 0.02274 | 0.001152 | 0.0008144 | 0.02274 | 0.02192 | 0.02355 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | 2 | 0.02723 | 0.003871 | 0.002737 | 0.02723 | 0.02449 | 0.02997 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | 3 | 0.01625 | 0.003043 | 0.001757 | 0.01616 | 0.01326 | 0.01934 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | 1 | 0.03107 |  |  | 0.03107 | 0.03107 | 0.03107 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | 3 | 0.02838 | 0.004135 | 0.002387 | 0.02791 | 0.0245 | 0.03273 |
| priming_treatment | CTRL | 10 | 0.02555 | 0.005896 | 0.001864 | 0.02475 | 0.01752 | 0.0354 |
| priming_treatment | LOWSAL | 9 | 0.02438 | 0.006845 | 0.002282 | 0.0245 | 0.01326 | 0.03273 |
| treatment | CTRL | 10 | 0.02555 | 0.005896 | 0.001864 | 0.02475 | 0.01752 | 0.0354 |
| treatment | LOWSAL | 9 | 0.02438 | 0.006845 | 0.002282 | 0.0245 | 0.01326 | 0.03273 |
| family_id | C1-TAMU-F001 | 5 | 0.0255 | 0.004223 | 0.001889 | 0.02542 | 0.01908 | 0.02997 |
| family_id | C1-TAMU-F002 | 5 | 0.01829 | 0.004438 | 0.001985 | 0.01752 | 0.01326 | 0.02516 |
| family_id | C1-TAMU-F003 | 4 | 0.03135 | 0.005042 | 0.002521 | 0.03283 | 0.02433 | 0.0354 |
| family_id | C1-TAMU-F004 | 3 | 0.02838 | 0.004135 | 0.002387 | 0.02791 | 0.0245 | 0.03273 |
| family_id | C1-TAMU-F005 | 2 | 0.02274 | 0.001152 | 0.0008144 | 0.02274 | 0.02192 | 0.02355 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000006482 | 0.000006482 | 0.3251 | 0.578 |
|  | family_id | 4 | 0.0004285 | 0.0001071 | 5.373 | 0.009 |
|  | Residuals | 13 | 0.0002592 | 0.00001994 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | LOWSAL | CTRL | -0.00117 | 0.694 |
| treatment | LOWSAL | CTRL | -0.00117 | 0.694 |
| family_id | C1-TAMU-F002 | C1-TAMU-F001 | -0.007211 | 0.156 |
| family_id | C1-TAMU-F003 | C1-TAMU-F001 | 0.00585 | 0.380 |
| family_id | C1-TAMU-F004 | C1-TAMU-F001 | 0.002884 | 1.000 |
| family_id | C1-TAMU-F005 | C1-TAMU-F001 | -0.002762 | 1.000 |
| family_id | C1-TAMU-F003 | C1-TAMU-F002 | 0.01306 | 0.005 |
| family_id | C1-TAMU-F004 | C1-TAMU-F002 | 0.01009 | 0.058 |
| family_id | C1-TAMU-F005 | C1-TAMU-F002 | 0.004449 | 0.957 |
| family_id | C1-TAMU-F004 | C1-TAMU-F003 | -0.002966 | 1.000 |
| family_id | C1-TAMU-F005 | C1-TAMU-F003 | -0.008611 | 0.262 |
| family_id | C1-TAMU-F005 | C1-TAMU-F004 | -0.005645 | 0.874 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | -0.003005 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | 0.007097 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | -0.001608 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | 0.002884 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | -0.008092 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | 0.006724 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F001 | 0.004038 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | 0.0101 | 0.747 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | 0.001397 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | 0.005889 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | -0.005087 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | 0.009729 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F002 | 0.007042 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | -0.008705 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | -0.004212 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | -0.01519 | 0.045 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | -0.0003727 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F003 | -0.003059 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | 0.004492 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | -0.006484 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | 0.008332 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-TAMU-F005 | 0.005645 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | -0.01098 | 0.531 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | 0.003839 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F001 | 0.001153 | 1.000 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | 0.01482 | 0.401 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F002 | 0.01213 | 0.186 |
| group | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F004 | priming_treatment LOWSAL · treatment LOWSAL · family_id C1-TAMU-F003 | -0.002686 | 1.000 |

### Resazurin SOP checks

- **Group size (SOP 9.1, n = 20 per group where possible):** 2 of 2 group(s) have fewer than 20 animals: priming_treatment CTRL · treatment CTRL (10); priming_treatment LOWSAL · treatment LOWSAL (9).
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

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

