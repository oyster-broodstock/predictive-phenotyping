# Data report: C1-UW-rztemptest

2026-12-23 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 6664514 + uncommitted changes

**C1-UW-rztemptest** (UW node) has 38 raw file(s), with 6 resazurin run(s) started on 5 date(s) (20250601, 20250610, 20250620, 20250627, 20250820), 6 plate(s) and 144 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): temp_c F = 13.42, p = <0.001.

> **Note:** Each `temp_c` group was on its own plate, so group and plate effects can't be separated. The tests treat animals as replicates; a difference could come from the plate rather than the treatment.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rztemptest |
| node | UW |
| cycle | C1 |
| title | TEST: resazurin at six temperatures (21-45 C) on seed oysters |
| assays | resazurin_runs;resazurin_reads;measurements |
| start_date | 2025-06-01 |
| end_date | 2025-08-20 |
| status | complete |
| contact_operator_id | UW-OP01 |
| drive_folder | NA |
| notes | TEST data set for the pipeline (2025 runs); oyster source and operator are placeholders |

Experiment README: [README.md](../../../../data/UW/C1-UW-rztemptest/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-UW-rztemptest.csv, sizes_C1-UW-rztemptest.csv, temperature_C1-UW-rztemptest.csv | 35 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 144 | 1: 144 |
| resazurin_curve_features | processed | 288 | 1: 240, 3: 48 |
| resazurin_metabolism | processed | 840 | 1: 696, 3: 140, 4: 4 |
| resazurin_reads | processed | 1021 | 1: 1017, 4: 4 |
| resazurin_runs | processed | 6 | 9: 6 |
| resazurin_summary | processed | 144 | 1: 120, 3: 24 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250601-01 | 2025-06-01 | 32 | 96_well | 1 | 0, 1, 2, 3, 4, 5 | 24 | 5 | 0 | UW-OP01 | UW-PR01 | Farm specific | Puget Sound | General excess | 9 |
| UW-RZ-20250610-01 | 2025-06-10 | 21 | 96_well | 1 | 0, 1, 2, 3, 4, 5 | 24 | 5 | 0 | UW-OP01 | UW-PR01 | Farm specific | Puget Sound | General excess | 9 |
| UW-RZ-20250610-02 | 2025-06-10 | 37 | 96_well | 1 | 0, 1, 2, 3, 4, 5 | 24 | 5 | 0 | UW-OP01 | UW-PR01 | Farm specific | Puget Sound | General excess | 9 |
| UW-RZ-20250620-01 | 2025-06-20 | 42 | 96_well | 1 | 0, 1, 2, 3, 4, 5 | 24 | 5 | 4 | UW-OP01 | UW-PR01 | Farm specific | Puget Sound | General excess | 9 |
| UW-RZ-20250627-01 | 2025-06-27 | 26 | 96_well | 1 | 0, 1, 2, 3, 5 | 24 | 5 | 0 | UW-OP01 | UW-PR01 | Farm specific | Puget Sound | General excess | 9 |
| UW-RZ-20250820-01 | 2025-08-20 | 45 | 96_well | 1 | 0, 1, 2, 3, 4, 5 | 24 | 6 | 0 | UW-OP01 | UW-PR01 | Farm specific | Puget Sound | General excess | 9 |

Required run fields still `NA` (the validator allows these only when the run is flagged 4 or 9):

| run_id | missing |
|---|---|
| UW-RZ-20250601-01 | reagent_lot, antibiotic, volume_ul |
| UW-RZ-20250610-01 | reagent_lot, antibiotic, volume_ul |
| UW-RZ-20250610-02 | reagent_lot, antibiotic, volume_ul |
| UW-RZ-20250620-01 | reagent_lot, antibiotic, volume_ul |
| UW-RZ-20250627-01 | reagent_lot, antibiotic, volume_ul |
| UW-RZ-20250820-01 | reagent_lot, antibiotic, volume_ul |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20250601-01 | not recorded (test data set) |
| UW-RZ-20250610-01 | not recorded (test data set) |
| UW-RZ-20250610-02 | not recorded (test data set) |
| UW-RZ-20250620-01 | not recorded (test data set) |
| UW-RZ-20250627-01 | not recorded (test data set) |
| UW-RZ-20250820-01 | not recorded (test data set) |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rztemptest_20250601.png](data_report_C1-UW-rztemptest_20261223_files/raw_rfu_by_plate_C1-UW-rztemptest_20250601.png)

![raw_rfu_by_plate_C1-UW-rztemptest_20250610.png](data_report_C1-UW-rztemptest_20261223_files/raw_rfu_by_plate_C1-UW-rztemptest_20250610.png)

![raw_rfu_by_plate_C1-UW-rztemptest_20250620.png](data_report_C1-UW-rztemptest_20261223_files/raw_rfu_by_plate_C1-UW-rztemptest_20250620.png)

![raw_rfu_by_plate_C1-UW-rztemptest_20250627.png](data_report_C1-UW-rztemptest_20261223_files/raw_rfu_by_plate_C1-UW-rztemptest_20250627.png)

![raw_rfu_by_plate_C1-UW-rztemptest_20250820.png](data_report_C1-UW-rztemptest_20261223_files/raw_rfu_by_plate_C1-UW-rztemptest_20250820.png)

## Incubation temperatures

From the temperature log: 141 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rztemptest.png](data_report_C1-UW-rztemptest_20261223_files/temperature_by_run_C1-UW-rztemptest.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250601-01 | 1 | 6 | 24 | 32 | 31.99 | 31.3 to 32.6 | -0.45 | ok |
| UW-RZ-20250610-01 | 1 | 6 | 25 | 21 | 21.02 | 20.5 to 21.8 | 0.43 | ok |
| UW-RZ-20250610-02 | 1 | 6 | 23 | 37 | 36.94 | 36.3 to 37.2 | -0.5 | ok |
| UW-RZ-20250620-01 | 1 | 6 | 25 | 42 | 41.93 | 41.1 to 42.4 | -0.42 | ok |
| UW-RZ-20250627-01 | 1 | 5 | 21 | 26 | 25.88 | 25.2 to 26.4 | -0.63 | ok |
| UW-RZ-20250820-01 | 1 | 6 | 23 | 45 | 44.88 | 44.4 to 45.3 | -0.57 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/temperature_summary_C1-UW-rztemptest.csv).

## Quality control

226 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/qc_flagged_C1-UW-rztemptest.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_curve_features | 3 | 2 of 6 reads flagged 4 and left out (plate reader overflow/saturated or unreadable valu... | 4 |
| resazurin_summary | 3 | 2 of 6 reads flagged 4 and left out (plate reader overflow/saturated or unreadable valu... | 2 |
| resazurin_metabolism | 4 | plate reader overflow/saturated or unreadable value | 4 |
| resazurin_reads | 4 | plate reader overflow/saturated or unreadable value | 4 |
| resazurin_runs | 9 | plates: 1 = P1; built from 6 export(s) started 20250601 (grid); no clock time in the ex... | 1 |
| resazurin_runs | 9 | plates: 1 = P1; built from 6 export(s) started 20250610 (grid); no clock time in the ex... | 1 |
| resazurin_runs | 9 | plates: 1 = P1; built from 6 export(s) started 20250620 (grid); no clock time in the ex... | 1 |
| resazurin_runs | 9 | plates: 1 = P1; built from 6 export(s) started 20250820 (grid); no clock time in the ex... | 1 |
| resazurin_runs | 9 | plates: 2 = P1; built from 5 export(s) started 20250627 (grid); no clock time in the ex... | 1 |
| resazurin_runs | 9 | plates: 2 = P1; built from 6 export(s) started 20250610 (grid); no clock time in the ex... | 1 |
| resazurin_metabolism | 3 | see resazurin_summary for this animal | 140 |
| resazurin_curve_features | 3 | signal levelled off before the final read (linear-phase check, SOP 13.6) | 44 |
| resazurin_summary | 3 | signal levelled off before the final read (linear-phase check, SOP 13.6) | 22 |

## Results

Each animal's AUC of `metabolism`. 144 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `temp_c`.

![curves_mean_by_group_C1-UW-rztemptest.png](data_report_C1-UW-rztemptest_20261223_files/curves_mean_by_group_C1-UW-rztemptest.png)

![auc_by_group_C1-UW-rztemptest.png](data_report_C1-UW-rztemptest_20261223_files/auc_by_group_C1-UW-rztemptest.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 21 | 24 | 1.584 | 1.095 | 0.2235 | 1.198 | 0.1765 | 4.054 |
| group | temp_c 26 | 24 | 1.808 | 0.887 | 0.1811 | 1.6 | 0.5821 | 4.412 |
| group | temp_c 32 | 24 | 5.036 | 3.549 | 0.7245 | 4.188 | 0.9304 | 16.65 |
| group | temp_c 37 | 24 | 3.845 | 4.185 | 0.8542 | 2.597 | 0.9006 | 21.75 |
| group | temp_c 42 | 24 | 3.26 | 1.448 | 0.2955 | 3.363 | 1.263 | 5.778 |
| group | temp_c 45 | 24 | 0.07825 | 0.1484 | 0.0303 | 0.04549 | -0.1629 | 0.3871 |

### ANOVA

Model: `y ~ temp_c`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | temp_c | 5 | 382.5 | 76.51 | 13.42 | <0.001 |
|  | Residuals | 138 | 786.8 | 5.702 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| temp_c | 26 | 21 | 0.2238 | 0.795 |
| temp_c | 32 | 21 | 3.452 | <0.001 |
| temp_c | 37 | 21 | 2.261 | 0.013 |
| temp_c | 42 | 21 | 1.676 | 0.098 |
| temp_c | 45 | 21 | -1.506 | 0.153 |
| temp_c | 32 | 26 | 3.228 | <0.001 |
| temp_c | 37 | 26 | 2.037 | 0.033 |
| temp_c | 42 | 26 | 1.452 | 0.153 |
| temp_c | 45 | 26 | -1.73 | 0.093 |
| temp_c | 37 | 32 | -1.191 | 0.259 |
| temp_c | 42 | 32 | -1.776 | 0.088 |
| temp_c | 45 | 32 | -4.958 | <0.001 |
| temp_c | 42 | 37 | -0.5848 | 0.795 |
| temp_c | 45 | 37 | -3.767 | <0.001 |
| temp_c | 45 | 42 | -3.182 | <0.001 |

### Resazurin SOP checks

- **Group size (SOP 9.1):** all 6 group(s) have at least 20 animals.
- **Linear phase (SOP 13.6):** the signal levelled off before the final read on 1 plate(s) (UW-RZ-20250620-01-P1); their 24 animal(s) are flagged 3. Consider a shorter time course, a lower temperature or a larger volume.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rztemptest/](../../../../outputs/analysis/UW/C1-UW-rztemptest/README.md).

- [qc_flagged_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/qc_flagged_C1-UW-rztemptest.csv)
- [runs_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/runs_C1-UW-rztemptest.csv)
- [analysis_data_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/analysis_data_C1-UW-rztemptest.csv)
- [auc_by_group_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/auc_by_group_C1-UW-rztemptest.csv)
- [curve_features_by_group_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/curve_features_by_group_C1-UW-rztemptest.csv)
- [trajectory_classes_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/trajectory_classes_C1-UW-rztemptest.csv)
- [anova_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/anova_C1-UW-rztemptest.csv)
- [pairwise_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/pairwise_C1-UW-rztemptest.csv)
- [temperature_readings_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/temperature_readings_C1-UW-rztemptest.csv)
- [temperature_summary_C1-UW-rztemptest.csv](../../../../outputs/analysis/UW/C1-UW-rztemptest/tables/temperature_summary_C1-UW-rztemptest.csv)
- [raw_rfu_by_plate_C1-UW-rztemptest_20250601.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/raw_rfu_by_plate_C1-UW-rztemptest_20250601.png)
- [raw_rfu_by_plate_C1-UW-rztemptest_20250610.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/raw_rfu_by_plate_C1-UW-rztemptest_20250610.png)
- [raw_rfu_by_plate_C1-UW-rztemptest_20250620.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/raw_rfu_by_plate_C1-UW-rztemptest_20250620.png)
- [raw_rfu_by_plate_C1-UW-rztemptest_20250627.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/raw_rfu_by_plate_C1-UW-rztemptest_20250627.png)
- [raw_rfu_by_plate_C1-UW-rztemptest_20250820.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/raw_rfu_by_plate_C1-UW-rztemptest_20250820.png)
- [curves_individual_C1-UW-rztemptest.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/curves_individual_C1-UW-rztemptest.png)
- [curves_mean_by_group_C1-UW-rztemptest.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/curves_mean_by_group_C1-UW-rztemptest.png)
- [auc_by_group_C1-UW-rztemptest.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/auc_by_group_C1-UW-rztemptest.png)
- [auc_by_plate_C1-UW-rztemptest.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/auc_by_plate_C1-UW-rztemptest.png)
- [temperature_by_run_C1-UW-rztemptest.png](../../../../outputs/analysis/UW/C1-UW-rztemptest/figures/temperature_by_run_C1-UW-rztemptest.png)

## Data files used

- [data/UW/C1-UW-rztemptest/processed/measurements_C1-UW-rztemptest_20250820_v1.csv](../../../../data/UW/C1-UW-rztemptest/processed/measurements_C1-UW-rztemptest_20250820_v1.csv)
- [data/UW/C1-UW-rztemptest/processed/resazurin_curve_features_C1-UW-rztemptest_20250820_v1.csv](../../../../data/UW/C1-UW-rztemptest/processed/resazurin_curve_features_C1-UW-rztemptest_20250820_v1.csv)
- [data/UW/C1-UW-rztemptest/processed/resazurin_metabolism_C1-UW-rztemptest_20250820_v1.csv](../../../../data/UW/C1-UW-rztemptest/processed/resazurin_metabolism_C1-UW-rztemptest_20250820_v1.csv)
- [data/UW/C1-UW-rztemptest/processed/resazurin_reads_C1-UW-rztemptest_20250820_v1.csv](../../../../data/UW/C1-UW-rztemptest/processed/resazurin_reads_C1-UW-rztemptest_20250820_v1.csv)
- [data/UW/C1-UW-rztemptest/processed/resazurin_runs_C1-UW-rztemptest_20250820_v1.csv](../../../../data/UW/C1-UW-rztemptest/processed/resazurin_runs_C1-UW-rztemptest_20250820_v1.csv)
- [data/UW/C1-UW-rztemptest/processed/resazurin_summary_C1-UW-rztemptest_20250820_v1.csv](../../../../data/UW/C1-UW-rztemptest/processed/resazurin_summary_C1-UW-rztemptest_20250820_v1.csv)

