# Data report: C1-UW-rzfamilytest

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 39d8700 + uncommitted changes

**C1-UW-rzfamilytest** (UW node) has 174 raw file(s), with 2 resazurin run(s) started on 2 date(s) (20250903, 20250904), 57 plate(s) and 4788 animal(s) analysed. Validation: **0 error(s)**, 6 warning(s) for this experiment. ANOVA on AUC (corrected_fc): family_id (between plates) F = 0.5328, p = 0.952; family_id (within plates) F = 5.294, p = <0.001.

> **Note:** Only 3145 of 4788 animals have a shell size, so results use the blank-corrected fold change (`corrected_fc`) for everyone. Set `metric = "metabolism"` to analyse only the measured animals.
> **Note:** 18 plate/timepoint(s) averaged more than 2 °C from their target incubation temperature (see Incubation temperatures).

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rzfamilytest |
| node | UW |
| cycle | C1 |
| title | TEST: resazurin across families |
| assays | resazurin_runs;resazurin_reads;measurements |
| start_date | 2025-09-03 |
| end_date | 2025-09-04 |
| status | complete |
| contact_operator_id | UW-OP01 |
| drive_folder | NA |
| notes | TEST data for pipeline |

Experiment README: [README.md](../../../../data/UW/C1-UW-rzfamilytest/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-UW-rzfamilytest_20250903.csv, sizes_C1-UW-rzfamilytest_20250903.csv, temperature_C1-UW-rzfamilytest_20250903.csv | 171 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 3192 | 1: 3145, 9: 47 |
| resazurin_curve_features | processed | 7933 | 1: 7767, 3: 166 |
| resazurin_metabolism | processed | 14364 | 1: 9186, 3: 249, 9: 4929 |
| resazurin_reads | processed | 16416 | 1: 16416 |
| resazurin_runs | processed | 2 | 2: 2 |
| resazurin_summary | processed | 4788 | 1: 3062, 3: 83, 9: 1643 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/UW/C1-UW-rzfamilytest/processed/resazurin_runs_C1-UW-rzfamilytest_20250904_v1.csv | 2,3 | excitation_nm | Differs from the expected value 530 in the SOP |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/20250903_plate1_T0.5.txt |  |  | 57 plate(s) have no T0 file, so their first read is used as the baseline (20250903 plate 1: T0.5; 20250903 plate 10: T0.5; 20250903 plate 11: T0.5; 20250903 plate 12: T0.5; ...). If the first read really was at 0 h, rename it T0 |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/sizes_C1-UW-rzfamilytest_20250903.csv |  |  | 1596 sample well(s) have no size: 20250904 1 A1; 20250904 1 A2; 20250904 1 A3; 20250904 1 A4; 20250904 1 A5; 20250904 1 A6 |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/temperature_C1-UW-rzfamilytest_20250903.csv |  |  | 39 plate(s) have no temperature readings: 20250903 14; 20250903 20; 20250903 21; 20250903 22; 20250903 23; 20250903 24 |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/temperature_C1-UW-rzfamilytest_20250903.csv |  |  | 20 plate read(s) have no temperature reading: 20250903 1 T0.5; 20250903 10 T0.5; 20250903 11 T0.5; 20250903 12 T1.5; 20250903 12 T2.5; 20250903 17 T1.5; ... |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/temperature_C1-UW-rzfamilytest_20250903.csv |  |  | 18 plate/timepoint(s) averaged more than 2 °C from their target temperature: 20250903 12 T0.5 21.5 °C (target 36); 20250903 13 T0.5 21.4 °C (target 36); 20250903 15 T0.5 22.1 °C (target 36); 20250903 16 T0.5 22.2 °C (target 36); 20250903 17 T0.5 21.9 °C (target 36); 20250903 19 T0.5 21.2 °C (target 36) |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250903-01 | 2025-09-03 | 36 | 96_well | 38 | 0.5, 1.5, 2.5 | 3192 | 456 | 0 | UW-OP04 | UW-PR01 | NA | NA | NA | 2 |
| UW-RZ-20250904-01 | 2025-09-04 | 36 | 96_well | 19 | 0.5, 1.5, 2.5 | 1596 | 228 | 0 | UW-OP04 | UW-PR01 | NA | NA | NA | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20250903-01 | none |
| UW-RZ-20250904-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzfamilytest_20250903.png](data_report_C1-UW-rzfamilytest_20261204_files/raw_rfu_by_plate_C1-UW-rzfamilytest_20250903.png)

![raw_rfu_by_plate_C1-UW-rzfamilytest_20250904.png](data_report_C1-UW-rzfamilytest_20261204_files/raw_rfu_by_plate_C1-UW-rzfamilytest_20250904.png)

## Incubation temperatures

From the temperature log: 34 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rzfamilytest.png](data_report_C1-UW-rzfamilytest_20261204_files/temperature_by_run_C1-UW-rzfamilytest.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250903-01 | 18 | 3 | 34 | 36 | 30.86 | 20.5 to 36.5 | -15.5 | check |

Plate/timepoints to check:

| run | date | plate | timepoint_h | n | mean | sd | min | max | target_c | deviation_c | check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250903-01 | 20250903 | plate10 | 2.5 | 1 | 32.4 |  | 32.4 | 32.4 | 36 | -3.6 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate11 | 1.5 | 1 | 33.5 |  | 33.5 | 33.5 | 36 | -2.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate12 | 0.5 | 1 | 21.5 |  | 21.5 | 21.5 | 36 | -14.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate13 | 0.5 | 1 | 21.4 |  | 21.4 | 21.4 | 36 | -14.6 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate13 | 1.5 | 1 | 29.1 |  | 29.1 | 29.1 | 36 | -6.9 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate13 | 2.5 | 1 | 33.2 |  | 33.2 | 33.2 | 36 | -2.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate15 | 0.5 | 1 | 22.1 |  | 22.1 | 22.1 | 36 | -13.9 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate15 | 2.5 | 1 | 33.2 |  | 33.2 | 33.2 | 36 | -2.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate16 | 0.5 | 1 | 22.2 |  | 22.2 | 22.2 | 36 | -13.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate16 | 1.5 | 1 | 33.6 |  | 33.6 | 33.6 | 36 | -2.4 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate17 | 0.5 | 1 | 21.9 |  | 21.9 | 21.9 | 36 | -14.1 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate18 | 1.5 | 1 | 31.5 |  | 31.5 | 31.5 | 36 | -4.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate19 | 0.5 | 1 | 21.2 |  | 21.2 | 21.2 | 36 | -14.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate2 | 1.5 | 1 | 30.1 |  | 30.1 | 30.1 | 36 | -5.9 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate4 | 1.5 | 1 | 33 |  | 33 | 33 | 36 | -3 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate7 | 0.5 | 1 | 21.7 |  | 21.7 | 21.7 | 36 | -14.3 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate8 | 0.5 | 1 | 20.5 |  | 20.5 | 20.5 | 36 | -15.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate9 | 0.5 | 1 | 21 |  | 21 | 21 | 36 | -15 | off by > 2 °C |

Every plate and timepoint: [temperature_summary_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/temperature_summary_C1-UW-rzfamilytest.csv).

## Quality control

7117 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/qc_flagged_C1-UW-rzfamilytest.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| measurements | 9 | no shell size | 47 |
| resazurin_summary | 9 | no shell_length_mm for this animal | 46 |
| resazurin_summary | 9 | no shell_length_mm for this animal; signal levelled off before the final read (linear-p... | 1 |
| resazurin_metabolism | 3 | see resazurin_summary for this animal | 249 |
| resazurin_metabolism | 9 | see resazurin_summary for this animal | 4929 |
| resazurin_summary | 9 | several measurements match this unit; add measurement_id to the reads | 1596 |
| resazurin_curve_features | 3 | signal levelled off before the final read (linear-phase check, SOP 13.6) | 166 |
| resazurin_summary | 3 | signal levelled off before the final read (linear-phase check, SOP 13.6) | 83 |

## Results

Each animal's AUC of `corrected_fc`. 4788 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `family_id`.

![curves_mean_by_group_C1-UW-rzfamilytest.png](data_report_C1-UW-rzfamilytest_20261204_files/curves_mean_by_group_C1-UW-rzfamilytest.png)

![auc_by_group_C1-UW-rzfamilytest.png](data_report_C1-UW-rzfamilytest_20261204_files/auc_by_group_C1-UW-rzfamilytest.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | family_id 35 | 126 | 4.114 | 1.888 | 0.1682 | 3.694 | 0.0427 | 13.17 |
| group | family_id 36 | 126 | 3.902 | 1.16 | 0.1033 | 3.807 | 0.2207 | 8.796 |
| group | family_id 37 | 126 | 6.243 | 3.29 | 0.2931 | 5.582 | 0.0305 | 19.56 |
| group | family_id 38 | 126 | 4.744 | 2.496 | 0.2223 | 4.166 | 0.1716 | 17.44 |
| group | family_id 39 | 126 | 6.649 | 4.334 | 0.3861 | 5.171 | 0.07587 | 20.38 |
| group | family_id 42 | 126 | 4.703 | 3.102 | 0.2763 | 4.107 | 0.04955 | 16.88 |
| group | family_id 43 | 126 | 4.615 | 2.621 | 0.2335 | 4.126 | 0.04026 | 20.36 |
| group | family_id 48 | 126 | 5.946 | 3.29 | 0.2931 | 4.997 | 1.375 | 22.09 |
| group | family_id 52 | 126 | 5.058 | 2.793 | 0.2488 | 4.789 | 0.2137 | 20.28 |
| group | family_id 53 | 126 | 6.008 | 3.174 | 0.2828 | 5.613 | 0.6396 | 19.16 |
| group | family_id 57 | 126 | 5.072 | 2.286 | 0.2037 | 4.637 | 1.01 | 12.76 |
| group | family_id 60 | 126 | 5.611 | 3.461 | 0.3084 | 4.748 | 0.8277 | 28.27 |
| group | family_id 62 | 126 | 4.866 | 2.338 | 0.2083 | 4.178 | 0.1157 | 13.72 |
| group | family_id 65 | 126 | 4.809 | 1.937 | 0.1725 | 4.385 | 1.111 | 12.88 |
| group | family_id 66 | 126 | 4.959 | 3.171 | 0.2825 | 4.305 | -0.01914 | 15.99 |
| group | family_id 67 | 126 | 4.04 | 3.31 | 0.2949 | 3.217 | 0.08736 | 23.03 |
| group | family_id 68 | 126 | 5.341 | 3.657 | 0.3258 | 4.237 | 0.03569 | 27.73 |
| group | family_id 69 | 126 | 4.008 | 2.792 | 0.2488 | 3.795 | -0.1557 | 19.7 |
| group | family_id 70 | 126 | 4.635 | 3.023 | 0.2693 | 3.908 | 0.4398 | 21.36 |
| group | family_id 71 | 126 | 5.022 | 3.099 | 0.2761 | 4.53 | 1.353 | 19.22 |
| group | family_id 72 | 126 | 4.555 | 2.463 | 0.2194 | 3.616 | 0.9375 | 14.32 |
| group | family_id 73 | 126 | 5.225 | 3.108 | 0.2769 | 4.483 | 0.02671 | 18.63 |
| group | family_id 74 | 126 | 5.764 | 2.545 | 0.2267 | 5.056 | 1.77 | 17.9 |
| group | family_id 76 | 126 | 4.759 | 2.279 | 0.2031 | 4.475 | 1.24 | 12.89 |
| group | family_id 77 | 126 | 3.864 | 2.609 | 0.2324 | 3.048 | 0.9252 | 16.9 |
| group | family_id 80 | 126 | 4.566 | 2.806 | 0.25 | 3.754 | -0.1684 | 15.54 |
| group | family_id 82 | 126 | 6.333 | 4.34 | 0.3867 | 4.258 | 0.009562 | 22.75 |
| group | family_id 83 | 126 | 10.54 | 10.77 | 0.9597 | 5.279 | 0.995 | 46.13 |
| group | family_id 84 | 126 | 4.921 | 2.239 | 0.1994 | 4.477 | 1.116 | 14.52 |
| group | family_id 85 | 126 | 5.307 | 3.943 | 0.3513 | 3.901 | 0.6268 | 20.22 |
| group | family_id 86 | 126 | 7.433 | 7.118 | 0.6342 | 4.68 | 0.5653 | 43.37 |
| group | family_id 87 | 126 | 9.609 | 8.277 | 0.7374 | 6.238 | 2.489 | 42.28 |
| group | family_id 88 | 126 | 9.107 | 8.089 | 0.7206 | 5.139 | -0.03921 | 34.06 |
| group | family_id 89 | 126 | 4.769 | 2.993 | 0.2666 | 3.787 | 1.498 | 17.77 |
| group | family_id 91 | 126 | 4.306 | 1.762 | 0.157 | 3.988 | 1.368 | 10.08 |
| group | family_id 92 | 126 | 4.737 | 2.421 | 0.2157 | 3.897 | 0.6837 | 11.19 |
| group | family_id 93 | 126 | 13.44 | 14.2 | 1.265 | 6.526 | 0.4133 | 60.31 |
| group | family_id 96 | 126 | 13.5 | 12.19 | 1.086 | 7.52 | 0.04234 | 57.79 |

### ANOVA

Model: `y ~ family_id + Error(plate_id)`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
| between plates | family_id | 34 | 33610 | 988.7 | 0.5328 | 0.952 |
| between plates | Residuals | 22 | 40820 | 1855 |  |  |
| within plates | family_id | 35 | 2538 | 72.53 | 5.294 | <0.001 |
| within plates | Residuals | 4696 | 64330 | 13.7 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| family_id | 36 | 35 | -0.2118 | 1.000 |
| family_id | 37 | 35 | 2.129 | 0.303 |
| family_id | 38 | 35 | 0.63 | 1.000 |
| family_id | 39 | 35 | 2.535 | 0.023 |
| family_id | 42 | 35 | 0.5887 | 1.000 |
| family_id | 43 | 35 | 0.5004 | 1.000 |
| family_id | 48 | 35 | 1.832 | 1.000 |
| family_id | 52 | 35 | 0.9441 | 1.000 |
| family_id | 53 | 35 | 1.894 | 1.000 |
| family_id | 57 | 35 | 0.9578 | 1.000 |
| family_id | 60 | 35 | 1.496 | 1.000 |
| family_id | 62 | 35 | 0.7518 | 1.000 |
| family_id | 65 | 35 | 0.6951 | 1.000 |
| family_id | 66 | 35 | 0.8444 | 1.000 |
| family_id | 67 | 35 | -0.07444 | 1.000 |
| family_id | 68 | 35 | 1.227 | 1.000 |
| family_id | 69 | 35 | -0.1061 | 1.000 |
| family_id | 70 | 35 | 0.5207 | 1.000 |
| family_id | 71 | 35 | 0.9078 | 1.000 |
| family_id | 72 | 35 | 0.4407 | 1.000 |
| family_id | 73 | 35 | 1.111 | 1.000 |
| family_id | 74 | 35 | 1.65 | 1.000 |
| family_id | 76 | 35 | 0.6446 | 1.000 |
| family_id | 77 | 35 | -0.2497 | 1.000 |
| family_id | 80 | 35 | 0.4523 | 1.000 |
| family_id | 82 | 35 | 2.219 | 0.179 |
| family_id | 83 | 35 | 6.429 | <0.001 |
| family_id | 84 | 35 | 0.8067 | 1.000 |
| family_id | 85 | 35 | 1.192 | 1.000 |
| family_id | 86 | 35 | 3.319 | <0.001 |
| family_id | 87 | 35 | 5.494 | <0.001 |
| family_id | 88 | 35 | 4.992 | <0.001 |
| family_id | 89 | 35 | 0.6546 | 1.000 |
| family_id | 91 | 35 | 0.1922 | 1.000 |
| family_id | 92 | 35 | 0.6227 | 1.000 |
| family_id | 93 | 35 | 9.322 | <0.001 |
| family_id | 96 | 35 | 9.382 | <0.001 |
| family_id | 37 | 36 | 2.341 | 0.084 |
| family_id | 38 | 36 | 0.8418 | 1.000 |
| family_id | 39 | 36 | 2.746 | 0.005 |

_... and 663 more rows (see the CSV)._

### Resazurin SOP checks

- **Linear phase (SOP 13.6):** the signal levelled off before the final read on 1 plate(s) (UW-RZ-20250903-01-P35); their 84 animal(s) are flagged 3. Consider a shorter time course, a lower temperature or a larger volume.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rzfamilytest/](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/README.md).

- [qc_flagged_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/qc_flagged_C1-UW-rzfamilytest.csv)
- [runs_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/runs_C1-UW-rzfamilytest.csv)
- [analysis_data_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/analysis_data_C1-UW-rzfamilytest.csv)
- [auc_by_group_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/auc_by_group_C1-UW-rzfamilytest.csv)
- [curve_features_by_group_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/curve_features_by_group_C1-UW-rzfamilytest.csv)
- [trajectory_classes_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/trajectory_classes_C1-UW-rzfamilytest.csv)
- [anova_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/anova_C1-UW-rzfamilytest.csv)
- [pairwise_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/pairwise_C1-UW-rzfamilytest.csv)
- [temperature_readings_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/temperature_readings_C1-UW-rzfamilytest.csv)
- [temperature_summary_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/temperature_summary_C1-UW-rzfamilytest.csv)
- [raw_rfu_by_plate_C1-UW-rzfamilytest_20250903.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/raw_rfu_by_plate_C1-UW-rzfamilytest_20250903.png)
- [raw_rfu_by_plate_C1-UW-rzfamilytest_20250904.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/raw_rfu_by_plate_C1-UW-rzfamilytest_20250904.png)
- [curves_individual_C1-UW-rzfamilytest.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/curves_individual_C1-UW-rzfamilytest.png)
- [curves_mean_by_group_C1-UW-rzfamilytest.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/curves_mean_by_group_C1-UW-rzfamilytest.png)
- [auc_by_group_C1-UW-rzfamilytest.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/auc_by_group_C1-UW-rzfamilytest.png)
- [auc_by_plate_C1-UW-rzfamilytest.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/auc_by_plate_C1-UW-rzfamilytest.png)
- [temperature_by_run_C1-UW-rzfamilytest.png](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/figures/temperature_by_run_C1-UW-rzfamilytest.png)

## Data files used

- [data/UW/C1-UW-rzfamilytest/processed/measurements_C1-UW-rzfamilytest_20250904_v1.csv](../../../../data/UW/C1-UW-rzfamilytest/processed/measurements_C1-UW-rzfamilytest_20250904_v1.csv)
- [data/UW/C1-UW-rzfamilytest/processed/resazurin_curve_features_C1-UW-rzfamilytest_20250904_v1.csv](../../../../data/UW/C1-UW-rzfamilytest/processed/resazurin_curve_features_C1-UW-rzfamilytest_20250904_v1.csv)
- [data/UW/C1-UW-rzfamilytest/processed/resazurin_metabolism_C1-UW-rzfamilytest_20250904_v1.csv](../../../../data/UW/C1-UW-rzfamilytest/processed/resazurin_metabolism_C1-UW-rzfamilytest_20250904_v1.csv)
- [data/UW/C1-UW-rzfamilytest/processed/resazurin_reads_C1-UW-rzfamilytest_20250904_v1.csv](../../../../data/UW/C1-UW-rzfamilytest/processed/resazurin_reads_C1-UW-rzfamilytest_20250904_v1.csv)
- [data/UW/C1-UW-rzfamilytest/processed/resazurin_runs_C1-UW-rzfamilytest_20250904_v1.csv](../../../../data/UW/C1-UW-rzfamilytest/processed/resazurin_runs_C1-UW-rzfamilytest_20250904_v1.csv)
- [data/UW/C1-UW-rzfamilytest/processed/resazurin_summary_C1-UW-rzfamilytest_20250904_v1.csv](../../../../data/UW/C1-UW-rzfamilytest/processed/resazurin_summary_C1-UW-rzfamilytest_20250904_v1.csv)

