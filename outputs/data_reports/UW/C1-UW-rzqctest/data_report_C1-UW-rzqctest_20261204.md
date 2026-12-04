# Data report: C1-UW-rzqctest

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit a56621d + uncommitted changes

**C1-UW-rzqctest** (UW node) has 14 raw file(s), with 2 resazurin run(s) started on 1 date(s) (20261203), 2 plate(s) and 39 animal(s) analysed. Validation: **0 error(s)**, 1 warning(s) for this experiment. ANOVA on AUC (metabolism): temp_c F = 67.54, p = <0.001; treatment F = 1.307, p = 0.261; family_id F = 2.004, p = 0.133.

> **Note:** Each `temp_c` group was on its own plate, so group and plate effects can't be separated. The tests treat animals as replicates; a difference could come from the plate rather than the treatment.
> **Note:** 1 plate/timepoint(s) averaged more than 2 °C from their target incubation temperature (see Incubation temperatures).

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rzqctest |
| node | UW |
| cycle | C1 |
| title | MOCK: test of the upload instructions and QC (resazurin at 20 and 36 C) |
| assays | resazurin_runs;resazurin_reads;measurements |
| start_date | 2026-12-03 |
| end_date | 2026-12-03 |
| status | complete |
| contact_operator_id | SR |
| drive_folder | NA |
| notes | MOCK DATA: synthetic upload made by following docs/upload_guide.md to test the instructions and the automatic checks |

Experiment README: [README.md](../../../../data/UW/C1-UW-rzqctest/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-UW-rzqctest.csv, sizes_C1-UW-rzqctest.csv, temperature_C1-UW-rzqctest.csv | 11 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 40 | 1: 39, 3: 1 |
| resazurin_curve_features | processed | 78 | 1: 76, 3: 2 |
| resazurin_metabolism | processed | 200 | 1: 190, 3: 5, 4: 5 |
| resazurin_reads | processed | 240 | 1: 235, 4: 5 |
| resazurin_runs | processed | 2 | 9: 2 |
| resazurin_summary | processed | 40 | 1: 38, 3: 1, 4: 1 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/UW/C1-UW-rzqctest/raw/temperature_C1-UW-rzqctest.csv |  |  | 1 plate/timepoint(s) averaged more than 2 °C from their target temperature: 20261203 2 T3 33.4 °C (target 36) |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261203-01 | 2026-12-03 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 5 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 9 |
| UW-RZ-20261203-02 | 2026-12-03 | 36 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 9 |

Required run fields still `NA` (the validator allows these only when the run is flagged 4 or 9):

| run_id | missing |
|---|---|
| UW-RZ-20261203-01 | gain |
| UW-RZ-20261203-02 | gain |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20261203-01 | none |
| UW-RZ-20261203-02 | incubator door left ajar before the T3 read; plate cooled to about 33.5 C |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzqctest_20261203.png](data_report_C1-UW-rzqctest_20261204_files/raw_rfu_by_plate_C1-UW-rzqctest_20261203.png)

## Incubation temperatures

From the temperature log: 40 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rzqctest.png](data_report_C1-UW-rzqctest_20261204_files/temperature_by_run_C1-UW-rzqctest.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261203-01 | 1 | 5 | 20 | 20 | 20.06 | 19.8 to 20.4 | 0.12 | ok |
| UW-RZ-20261203-02 | 1 | 5 | 20 | 36 | 35.5 | 33.2 to 36.4 | -2.62 | check |

Plate/timepoints to check:

| run | date | plate | timepoint_h | n | mean | sd | min | max | target_c | deviation_c | check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261203-02 | 20261203 | plate2 | 3 | 4 | 33.38 | 0.17 | 33.2 | 33.6 | 36 | -2.62 | off by > 2 °C |

Every plate and timepoint: [temperature_summary_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/temperature_summary_C1-UW-rzqctest.csv).

## Quality control

22 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/qc_flagged_C1-UW-rzqctest.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_summary | 4 | 5 of 5 reads flagged 4 and left out (excluded in plate metadata: oyster gaping before T0) | 1 |
| resazurin_metabolism | 4 | excluded in plate metadata: oyster gaping before T0 | 5 |
| resazurin_reads | 4 | excluded in plate metadata: oyster gaping before T0 | 5 |
| resazurin_runs | 9 | plate averaged 33.4 C at T3 (target 36 C); back on target at T4; plates: 2 = P1; built ... | 1 |
| resazurin_runs | 9 | plates: 1 = P1; built from 5 export(s) started 20261203 (grid); left out: 20261203_plat... | 1 |
| resazurin_metabolism | 3 | see resazurin_summary for this animal | 5 |
| measurements | 3 | shell chipped during measuring; MOCK DATA | 1 |
| resazurin_curve_features | 3 | size measurement UW-RZ-20261203-02-P1-C2 flagged 3 | 2 |
| resazurin_summary | 3 | size measurement UW-RZ-20261203-02-P1-C2 flagged 3 | 1 |

## Results

Each animal's AUC of `metabolism`. 39 animal(s) analysed; 1 left out because they are flagged 4 or 9 or have no AUC. Groups: `temp_c`, `treatment`, `family_id`.

![curves_mean_by_group_C1-UW-rzqctest.png](data_report_C1-UW-rzqctest_20261204_files/curves_mean_by_group_C1-UW-rzqctest.png)

![auc_by_group_C1-UW-rzqctest.png](data_report_C1-UW-rzqctest_20261204_files/auc_by_group_C1-UW-rzqctest.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 20 · treatment control · family_id C1-UW-F001 | 2 | 0.1389 | 0.06837 | 0.04834 | 0.1389 | 0.09057 | 0.1873 |
| group | temp_c 20 · treatment control · family_id C1-UW-F002 | 3 | 0.1747 | 0.01949 | 0.01125 | 0.1836 | 0.1524 | 0.1882 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | 3 | 0.1365 | 0.06237 | 0.03601 | 0.1013 | 0.09972 | 0.2085 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | 3 | 0.1743 | 0.02204 | 0.01272 | 0.1776 | 0.1508 | 0.1945 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | 2 | 0.1237 | 0.0177 | 0.01251 | 0.1237 | 0.1112 | 0.1362 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | 2 | 0.1243 | 0.03891 | 0.02751 | 0.1243 | 0.09677 | 0.1518 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | 2 | 0.2055 | 0.0129 | 0.009122 | 0.2055 | 0.1964 | 0.2146 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | 2 | 0.2167 | 0.01897 | 0.01342 | 0.2167 | 0.2032 | 0.2301 |
| group | temp_c 36 · treatment control · family_id C1-UW-F001 | 3 | 0.4659 | 0.1118 | 0.06454 | 0.4536 | 0.3608 | 0.5833 |
| group | temp_c 36 · treatment control · family_id C1-UW-F002 | 3 | 0.4146 | 0.0666 | 0.03845 | 0.4285 | 0.3422 | 0.4732 |
| group | temp_c 36 · treatment control · family_id C1-UW-F003 | 3 | 0.5637 | 0.2103 | 0.1214 | 0.5585 | 0.3561 | 0.7765 |
| group | temp_c 36 · treatment control · family_id C1-UW-F004 | 3 | 0.5318 | 0.1539 | 0.08887 | 0.6135 | 0.3543 | 0.6277 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F001 | 2 | 0.3284 | 0.1132 | 0.08002 | 0.3284 | 0.2484 | 0.4084 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F002 | 2 | 0.2908 | 0.05997 | 0.0424 | 0.2908 | 0.2484 | 0.3332 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F003 | 2 | 0.4559 | 0.1195 | 0.08447 | 0.4559 | 0.3714 | 0.5403 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F004 | 2 | 0.5345 | 0.3387 | 0.2395 | 0.5345 | 0.295 | 0.7741 |
| temp_c | 20 | 19 | 0.1618 | 0.04474 | 0.01026 | 0.1776 | 0.09057 | 0.2301 |
| temp_c | 36 | 20 | 0.4574 | 0.1576 | 0.03524 | 0.4185 | 0.2484 | 0.7765 |
| treatment | control | 23 | 0.3332 | 0.1997 | 0.04163 | 0.3422 | 0.09057 | 0.7765 |
| treatment | heat-hardened | 16 | 0.285 | 0.1752 | 0.04379 | 0.2392 | 0.09677 | 0.7741 |
| family_id | C1-UW-F001 | 9 | 0.2866 | 0.173 | 0.05766 | 0.2484 | 0.09057 | 0.5833 |
| family_id | C1-UW-F002 | 10 | 0.2598 | 0.1278 | 0.04042 | 0.2183 | 0.09677 | 0.4732 |
| family_id | C1-UW-F003 | 10 | 0.3423 | 0.2231 | 0.07055 | 0.2854 | 0.09972 | 0.7765 |
| family_id | C1-UW-F004 | 10 | 0.3621 | 0.2255 | 0.0713 | 0.2625 | 0.1508 | 0.7741 |

### ANOVA

Model: `y ~ temp_c + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | temp_c | 1 | 0.8511 | 0.8511 | 67.54 | <0.001 |
|  | treatment | 1 | 0.01647 | 0.01647 | 1.307 | 0.261 |
|  | family_id | 3 | 0.07574 | 0.02525 | 2.004 | 0.133 |
|  | Residuals | 33 | 0.4158 | 0.0126 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| temp_c | 36 | 20 | 0.2956 | <0.001 |
| treatment | heat-hardened | control | -0.04819 | 0.441 |
| family_id | C1-UW-F002 | C1-UW-F001 | -0.0268 | 1.000 |
| family_id | C1-UW-F003 | C1-UW-F001 | 0.05572 | 1.000 |
| family_id | C1-UW-F004 | C1-UW-F001 | 0.07545 | 1.000 |
| family_id | C1-UW-F003 | C1-UW-F002 | 0.08252 | 1.000 |
| family_id | C1-UW-F004 | C1-UW-F002 | 0.1022 | 1.000 |
| family_id | C1-UW-F004 | C1-UW-F003 | 0.01973 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.03579 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | -0.00239 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.03537 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | -0.01524 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | -0.01463 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.06657 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.07774 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.327 | 0.645 |
| group | temp_c 36 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.2757 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.4248 | 0.087 |
| group | temp_c 36 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.3929 | 0.169 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.1895 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.1519 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.317 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.3956 | 0.330 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.03818 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.0004151 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.05103 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.05042 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.03078 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.04195 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.2912 | 0.647 |
| group | temp_c 36 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.2399 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.389 | 0.070 |
| group | temp_c 36 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.3571 | 0.150 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.1537 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.1161 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.2812 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.3598 | 0.333 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F003 | 0.03776 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.01285 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.01224 | 1.000 |

_... and 88 more rows (see the CSV)._

### Resazurin SOP checks

- **Group size (SOP 9.1, n = 20 per group where possible):** 4 of 4 group(s) have fewer than 20 animals: temp_c 20 · treatment control (11); temp_c 20 · treatment heat-hardened (8); temp_c 36 · treatment control (12); temp_c 36 · treatment heat-hardened (8).
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rzqctest/](../../../../outputs/analysis/UW/C1-UW-rzqctest/README.md).

- [qc_flagged_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/qc_flagged_C1-UW-rzqctest.csv)
- [runs_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/runs_C1-UW-rzqctest.csv)
- [analysis_data_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/analysis_data_C1-UW-rzqctest.csv)
- [auc_by_group_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/auc_by_group_C1-UW-rzqctest.csv)
- [curve_features_by_group_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/curve_features_by_group_C1-UW-rzqctest.csv)
- [trajectory_classes_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/trajectory_classes_C1-UW-rzqctest.csv)
- [anova_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/anova_C1-UW-rzqctest.csv)
- [pairwise_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/pairwise_C1-UW-rzqctest.csv)
- [temperature_readings_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/temperature_readings_C1-UW-rzqctest.csv)
- [temperature_summary_C1-UW-rzqctest.csv](../../../../outputs/analysis/UW/C1-UW-rzqctest/tables/temperature_summary_C1-UW-rzqctest.csv)
- [raw_rfu_by_plate_C1-UW-rzqctest_20261203.png](../../../../outputs/analysis/UW/C1-UW-rzqctest/figures/raw_rfu_by_plate_C1-UW-rzqctest_20261203.png)
- [curves_individual_C1-UW-rzqctest.png](../../../../outputs/analysis/UW/C1-UW-rzqctest/figures/curves_individual_C1-UW-rzqctest.png)
- [curves_mean_by_group_C1-UW-rzqctest.png](../../../../outputs/analysis/UW/C1-UW-rzqctest/figures/curves_mean_by_group_C1-UW-rzqctest.png)
- [auc_by_group_C1-UW-rzqctest.png](../../../../outputs/analysis/UW/C1-UW-rzqctest/figures/auc_by_group_C1-UW-rzqctest.png)
- [auc_by_plate_C1-UW-rzqctest.png](../../../../outputs/analysis/UW/C1-UW-rzqctest/figures/auc_by_plate_C1-UW-rzqctest.png)
- [temperature_by_run_C1-UW-rzqctest.png](../../../../outputs/analysis/UW/C1-UW-rzqctest/figures/temperature_by_run_C1-UW-rzqctest.png)

## Data files used

- [data/UW/C1-UW-rzqctest/processed/measurements_C1-UW-rzqctest_20261203_v1.csv](../../../../data/UW/C1-UW-rzqctest/processed/measurements_C1-UW-rzqctest_20261203_v1.csv)
- [data/UW/C1-UW-rzqctest/processed/resazurin_curve_features_C1-UW-rzqctest_20261203_v1.csv](../../../../data/UW/C1-UW-rzqctest/processed/resazurin_curve_features_C1-UW-rzqctest_20261203_v1.csv)
- [data/UW/C1-UW-rzqctest/processed/resazurin_metabolism_C1-UW-rzqctest_20261203_v1.csv](../../../../data/UW/C1-UW-rzqctest/processed/resazurin_metabolism_C1-UW-rzqctest_20261203_v1.csv)
- [data/UW/C1-UW-rzqctest/processed/resazurin_reads_C1-UW-rzqctest_20261203_v1.csv](../../../../data/UW/C1-UW-rzqctest/processed/resazurin_reads_C1-UW-rzqctest_20261203_v1.csv)
- [data/UW/C1-UW-rzqctest/processed/resazurin_runs_C1-UW-rzqctest_20261203_v1.csv](../../../../data/UW/C1-UW-rzqctest/processed/resazurin_runs_C1-UW-rzqctest_20261203_v1.csv)
- [data/UW/C1-UW-rzqctest/processed/resazurin_summary_C1-UW-rzqctest_20261203_v1.csv](../../../../data/UW/C1-UW-rzqctest/processed/resazurin_summary_C1-UW-rzqctest_20261203_v1.csv)

