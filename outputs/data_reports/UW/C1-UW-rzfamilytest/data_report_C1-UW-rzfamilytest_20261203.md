# Data report: C1-UW-rzfamilytest

2026-12-03 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 5f6f283 + uncommitted changes

**C1-UW-rzfamilytest** (UW node) has 174 raw file(s), with 2 resazurin run(s) started on 2 date(s) (20250903, 20250904), 57 plate(s) and 4788 animal(s) analysed. Validation: **1 error(s)**, 7 warning(s) for this experiment. ANOVA on AUC (corrected_fc): family_id (between plates) F = 0.5476, p = 0.944; family_id (within plates) F = 5.294, p = <0.001.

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
| start_date | 9/3/25 |
| end_date | 9/4/25 |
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
| resazurin_curve_features | processed | 7933 | 1: 7933 |
| resazurin_metabolism | processed | 14364 | 1: 9435, 9: 4929 |
| resazurin_reads | processed | 16416 | 1: 16416 |
| resazurin_runs | processed | 2 | 2: 2 |
| resazurin_summary | processed | 4788 | 1: 3145, 9: 1643 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| ERROR | data/UW/C1-UW-rzfamilytest/raw/plate_metadata_C1-UW-rzfamilytest_20250903.csv |  |  | operator_id must be the same for every well of a plate (plates: 20250903 1) |
| WARNING | data/UW/C1-UW-rzfamilytest/processed/resazurin_runs_C1-UW-rzfamilytest_20250904_v1.csv | 2,3 | excitation_nm | Differs from the expected value 530 in the SOP |
| WARNING | data/UW/C1-UW-rzfamilytest/processed/resazurin_runs_C1-UW-rzfamilytest_20250904_v1.csv | 2,3 | run_date | run_date is outside the experiment's start/end dates in metadata/experiments.csv |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/20250903_plate1_T0.5.txt |  |  | 57 plate(s) have no T0 file, so their first read is used as the baseline (20250903 plate 1: T0.5; 20250903 plate 10: T0.5; 20250903 plate 11: T0.5; 20250903 plate 12: T0.5; ...). If the first read really was at 0 h, rename it T0 |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/sizes_C1-UW-rzfamilytest_20250903.csv |  |  | 1596 sample well(s) have no size: 20250904 1 A1; 20250904 1 A2; 20250904 1 A3; 20250904 1 A4; 20250904 1 A5; 20250904 1 A6 |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/temperature_C1-UW-rzfamilytest_20250903.csv |  |  | 39 plate(s) have no temperature readings: 20250903 14; 20250903 20; 20250903 21; 20250903 22; 20250903 23; 20250903 24 |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/temperature_C1-UW-rzfamilytest_20250903.csv |  |  | 34 plate/timepoint(s) have fewer than 3 readings (3-5 expected): 20250903 12 T0.5 (1); 20250903 13 T0.5 (1); 20250903 15 T0.5 (1); 20250903 16 T0.5 (1); 20250903 17 T0.5 (1); 20250903 19 T0.5 (1) |
| WARNING | data/UW/C1-UW-rzfamilytest/raw/temperature_C1-UW-rzfamilytest_20250903.csv |  |  | 18 plate/timepoint(s) averaged more than 2 °C from their target temperature: 20250903 12 T0.5 21.5 °C (target 36); 20250903 13 T0.5 21.4 °C (target 36); 20250903 15 T0.5 22.1 °C (target 36); 20250903 16 T0.5 22.2 °C (target 36); 20250903 17 T0.5 21.9 °C (target 36); 20250903 19 T0.5 21.2 °C (target 36) |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250903-01 | 2025-09-03 | 36 | 96_well | 38 | 0.5, 1.5, 2.5 | 3192 | 456 | 0 | UW-OP01 | UW-PR01 | 2 |
| UW-RZ-20250904-01 | 2025-09-04 | 36 | 96_well | 19 | 0.5, 1.5, 2.5 | 1596 | 228 | 0 | UW-OP04 | UW-PR01 | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20250903-01 | none |
| UW-RZ-20250904-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzfamilytest_20250903.png](data_report_C1-UW-rzfamilytest_20261203_files/raw_rfu_by_plate_C1-UW-rzfamilytest_20250903.png)

![raw_rfu_by_plate_C1-UW-rzfamilytest_20250904.png](data_report_C1-UW-rzfamilytest_20261203_files/raw_rfu_by_plate_C1-UW-rzfamilytest_20250904.png)

## Incubation temperatures

From the temperature log: 34 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rzfamilytest.png](data_report_C1-UW-rzfamilytest_20261203_files/temperature_by_run_C1-UW-rzfamilytest.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250903-01 | 18 | 3 | 34 | 36 | 30.86 | 20.5 to 36.5 | -15.5 | check |

Plate/timepoints to check:

| run | date | plate | timepoint_h | n | mean | sd | min | max | target_c | deviation_c | check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20250903-01 | 20250903 | plate1 | 1.5 | 1 | 34.6 |  | 34.6 | 34.6 | 36 | -1.4 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate1 | 2.5 | 1 | 35.4 |  | 35.4 | 35.4 | 36 | -0.6 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate10 | 1.5 | 1 | 36.5 |  | 36.5 | 36.5 | 36 | 0.5 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate10 | 2.5 | 1 | 32.4 |  | 32.4 | 32.4 | 36 | -3.6 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate11 | 1.5 | 1 | 33.5 |  | 33.5 | 33.5 | 36 | -2.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate11 | 2.5 | 1 | 36.3 |  | 36.3 | 36.3 | 36 | 0.3 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate12 | 0.5 | 1 | 21.5 |  | 21.5 | 21.5 | 36 | -14.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate13 | 0.5 | 1 | 21.4 |  | 21.4 | 21.4 | 36 | -14.6 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate13 | 1.5 | 1 | 29.1 |  | 29.1 | 29.1 | 36 | -6.9 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate13 | 2.5 | 1 | 33.2 |  | 33.2 | 33.2 | 36 | -2.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate15 | 0.5 | 1 | 22.1 |  | 22.1 | 22.1 | 36 | -13.9 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate15 | 1.5 | 1 | 35.1 |  | 35.1 | 35.1 | 36 | -0.9 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate15 | 2.5 | 1 | 33.2 |  | 33.2 | 33.2 | 36 | -2.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate16 | 0.5 | 1 | 22.2 |  | 22.2 | 22.2 | 36 | -13.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate16 | 1.5 | 1 | 33.6 |  | 33.6 | 33.6 | 36 | -2.4 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate16 | 2.5 | 1 | 35.4 |  | 35.4 | 35.4 | 36 | -0.6 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate17 | 0.5 | 1 | 21.9 |  | 21.9 | 21.9 | 36 | -14.1 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate18 | 1.5 | 1 | 31.5 |  | 31.5 | 31.5 | 36 | -4.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate18 | 2.5 | 1 | 36.5 |  | 36.5 | 36.5 | 36 | 0.5 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate19 | 0.5 | 1 | 21.2 |  | 21.2 | 21.2 | 36 | -14.8 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate19 | 1.5 | 1 | 35 |  | 35 | 35 | 36 | -1 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate19 | 2.5 | 1 | 34.5 |  | 34.5 | 34.5 | 36 | -1.5 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate2 | 1.5 | 1 | 30.1 |  | 30.1 | 30.1 | 36 | -5.9 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate3 | 2.5 | 1 | 35.9 |  | 35.9 | 35.9 | 36 | -0.1 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate4 | 1.5 | 1 | 33 |  | 33 | 33 | 36 | -3 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate5 | 1.5 | 1 | 36.4 |  | 36.4 | 36.4 | 36 | 0.4 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate5 | 2.5 | 1 | 35.8 |  | 35.8 | 35.8 | 36 | -0.2 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate6 | 1.5 | 1 | 34.3 |  | 34.3 | 34.3 | 36 | -1.7 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate6 | 2.5 | 1 | 35.6 |  | 35.6 | 35.6 | 36 | -0.4 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate7 | 0.5 | 1 | 21.7 |  | 21.7 | 21.7 | 36 | -14.3 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate8 | 0.5 | 1 | 20.5 |  | 20.5 | 20.5 | 36 | -15.5 | off by > 2 °C |
| UW-RZ-20250903-01 | 20250903 | plate8 | 1.5 | 1 | 34 |  | 34 | 34 | 36 | -2 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate8 | 2.5 | 1 | 34.9 |  | 34.9 | 34.9 | 36 | -1.1 | < 3 readings |
| UW-RZ-20250903-01 | 20250903 | plate9 | 0.5 | 1 | 21 |  | 21 | 21 | 36 | -15 | off by > 2 °C |

Every plate and timepoint: [temperature_summary_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/temperature_summary_C1-UW-rzfamilytest.csv).

## Quality control

6619 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-rzfamilytest.csv](../../../../outputs/analysis/UW/C1-UW-rzfamilytest/tables/qc_flagged_C1-UW-rzfamilytest.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| measurements | 9 | no shell length | 47 |
| resazurin_summary | 9 | no shell_length_mm for this animal | 47 |
| resazurin_metabolism | 9 | see resazurin_summary for this animal | 4929 |
| resazurin_summary | 9 | several measurements match this unit; add measurement_id to the reads | 1596 |

## Results

Each animal's AUC of `corrected_fc`. 4788 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `family_id`.

![curves_mean_by_group_C1-UW-rzfamilytest.png](data_report_C1-UW-rzfamilytest_20261203_files/curves_mean_by_group_C1-UW-rzfamilytest.png)

![auc_by_group_C1-UW-rzfamilytest.png](data_report_C1-UW-rzfamilytest_20261203_files/auc_by_group_C1-UW-rzfamilytest.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | family_id 35 | 126 | 4.093 | 1.87 | 0.1666 | 3.692 | 0.07295 | 13.18 |
| group | family_id 36 | 126 | 3.881 | 1.162 | 0.1035 | 3.802 | 0.1157 | 8.691 |
| group | family_id 37 | 126 | 6.307 | 3.278 | 0.292 | 5.658 | 0.1076 | 19.74 |
| group | family_id 38 | 126 | 4.663 | 2.442 | 0.2175 | 4.12 | -0.04678 | 17.23 |
| group | family_id 39 | 126 | 6.691 | 4.32 | 0.3849 | 5.251 | 0.1194 | 20.39 |
| group | family_id 42 | 126 | 4.692 | 3.121 | 0.2781 | 4.043 | 0.0695 | 16.9 |
| group | family_id 43 | 126 | 4.531 | 2.597 | 0.2314 | 4.118 | -0.1781 | 20.14 |
| group | family_id 48 | 126 | 5.974 | 3.348 | 0.2983 | 4.947 | 1.258 | 22.27 |
| group | family_id 52 | 126 | 5.026 | 2.816 | 0.2508 | 4.761 | -0.01785 | 20.42 |
| group | family_id 53 | 126 | 5.988 | 3.192 | 0.2844 | 5.643 | 0.408 | 19.3 |
| group | family_id 57 | 126 | 5.097 | 2.281 | 0.2032 | 4.633 | 1.068 | 12.78 |
| group | family_id 60 | 126 | 5.659 | 3.423 | 0.305 | 4.853 | 1.164 | 28.61 |
| group | family_id 62 | 126 | 4.92 | 2.336 | 0.2081 | 4.258 | -0.07108 | 13.54 |
| group | family_id 65 | 126 | 4.699 | 1.957 | 0.1743 | 4.242 | 0.9063 | 12.93 |
| group | family_id 66 | 126 | 4.855 | 3.154 | 0.281 | 4.207 | -0.1777 | 15.79 |
| group | family_id 67 | 126 | 4.044 | 3.339 | 0.2975 | 3.144 | 0.1557 | 23.11 |
| group | family_id 68 | 126 | 5.46 | 3.668 | 0.3267 | 4.374 | 0.0007484 | 27.77 |
| group | family_id 69 | 126 | 4.086 | 2.803 | 0.2497 | 3.9 | -0.1676 | 19.91 |
| group | family_id 70 | 126 | 4.621 | 3.015 | 0.2686 | 3.883 | 0.4066 | 21.3 |
| group | family_id 71 | 126 | 5.044 | 3.117 | 0.2777 | 4.495 | 1.355 | 19.32 |
| group | family_id 72 | 126 | 4.49 | 2.398 | 0.2136 | 3.625 | 0.9466 | 14.09 |
| group | family_id 73 | 126 | 5.22 | 3.1 | 0.2761 | 4.488 | -0.008426 | 18.6 |
| group | family_id 74 | 126 | 5.755 | 2.548 | 0.227 | 5.047 | 1.735 | 17.92 |
| group | family_id 76 | 126 | 4.752 | 2.278 | 0.203 | 4.462 | 1.178 | 12.94 |
| group | family_id 77 | 126 | 3.898 | 2.638 | 0.235 | 3.039 | 0.9512 | 17.01 |
| group | family_id 80 | 126 | 4.446 | 2.768 | 0.2466 | 3.597 | -0.327 | 15.32 |
| group | family_id 82 | 126 | 6.363 | 4.366 | 0.389 | 4.266 | 0.01798 | 22.83 |
| group | family_id 83 | 126 | 10.56 | 10.81 | 0.9628 | 5.248 | 1.074 | 46.21 |
| group | family_id 84 | 126 | 4.794 | 2.28 | 0.2031 | 4.35 | 0.8828 | 14.52 |
| group | family_id 85 | 126 | 5.273 | 3.98 | 0.3545 | 3.812 | 0.4484 | 20.25 |
| group | family_id 86 | 126 | 7.515 | 7.125 | 0.6347 | 4.651 | 0.4194 | 43.42 |
| group | family_id 87 | 126 | 9.595 | 8.278 | 0.7374 | 6.217 | 2.372 | 42.25 |
| group | family_id 88 | 126 | 9.129 | 8.061 | 0.7182 | 5.188 | 0.07264 | 34.03 |
| group | family_id 89 | 126 | 4.681 | 3.011 | 0.2683 | 3.687 | 1.265 | 17.77 |
| group | family_id 91 | 126 | 4.321 | 1.772 | 0.1579 | 4.028 | 1.415 | 10.11 |
| group | family_id 92 | 126 | 4.815 | 2.388 | 0.2127 | 4.077 | 0.7197 | 11.18 |
| group | family_id 93 | 126 | 13.51 | 14.17 | 1.262 | 6.657 | 0.4286 | 60.33 |
| group | family_id 96 | 126 | 13.58 | 12.16 | 1.083 | 7.618 | 0.2508 | 57.81 |

### ANOVA

Model: `y ~ family_id + Error(plate_id)`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
| between plates | family_id | 34 | 34320 | 1009 | 0.5476 | 0.944 |
| between plates | Residuals | 22 | 40550 | 1843 |  |  |
| within plates | family_id | 35 | 2538 | 72.53 | 5.294 | <0.001 |
| within plates | Residuals | 4696 | 64330 | 13.7 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| family_id | 36 | 35 | -0.2128 | 1.000 |
| family_id | 37 | 35 | 2.214 | 0.181 |
| family_id | 38 | 35 | 0.57 | 1.000 |
| family_id | 39 | 35 | 2.598 | 0.015 |
| family_id | 42 | 35 | 0.5989 | 1.000 |
| family_id | 43 | 35 | 0.4382 | 1.000 |
| family_id | 48 | 35 | 1.881 | 1.000 |
| family_id | 52 | 35 | 0.9323 | 1.000 |
| family_id | 53 | 35 | 1.894 | 1.000 |
| family_id | 57 | 35 | 1.003 | 1.000 |
| family_id | 60 | 35 | 1.566 | 1.000 |
| family_id | 62 | 35 | 0.8266 | 1.000 |
| family_id | 65 | 35 | 0.6058 | 1.000 |
| family_id | 66 | 35 | 0.7617 | 1.000 |
| family_id | 67 | 35 | -0.04898 | 1.000 |
| family_id | 68 | 35 | 1.367 | 1.000 |
| family_id | 69 | 35 | -0.007024 | 1.000 |
| family_id | 70 | 35 | 0.5274 | 1.000 |
| family_id | 71 | 35 | 0.9509 | 1.000 |
| family_id | 72 | 35 | 0.3971 | 1.000 |
| family_id | 73 | 35 | 1.127 | 1.000 |
| family_id | 74 | 35 | 1.661 | 1.000 |
| family_id | 76 | 35 | 0.6584 | 1.000 |
| family_id | 77 | 35 | -0.1956 | 1.000 |
| family_id | 80 | 35 | 0.3527 | 1.000 |
| family_id | 82 | 35 | 2.27 | 0.129 |
| family_id | 83 | 35 | 6.463 | <0.001 |
| family_id | 84 | 35 | 0.7005 | 1.000 |
| family_id | 85 | 35 | 1.18 | 1.000 |
| family_id | 86 | 35 | 3.422 | <0.001 |
| family_id | 87 | 35 | 5.502 | <0.001 |
| family_id | 88 | 35 | 5.036 | <0.001 |
| family_id | 89 | 35 | 0.5877 | 1.000 |
| family_id | 91 | 35 | 0.228 | 1.000 |
| family_id | 92 | 35 | 0.7221 | 1.000 |
| family_id | 93 | 35 | 9.421 | <0.001 |
| family_id | 96 | 35 | 9.486 | <0.001 |
| family_id | 37 | 36 | 2.426 | 0.048 |
| family_id | 38 | 36 | 0.7827 | 1.000 |
| family_id | 39 | 36 | 2.811 | 0.003 |

_... and 663 more rows (see the CSV)._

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

