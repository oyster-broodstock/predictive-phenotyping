# Data report: C1-UW-bobbyqc

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 782eac3 + uncommitted changes

**C1-UW-bobbyqc** (UW node) has 16 raw file(s), with 2 resazurin run(s) started on 1 date(s) (20261202), 2 plate(s) and 40 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): temp_c F = 54.39, p = <0.001; treatment F = 2.791, p = 0.104; family_id F = 4.992, p = 0.006.

> **Note:** Each `temp_c` group was on its own plate, so group and plate effects can't be separated. The tests treat animals as replicates; a difference could come from the plate rather than the treatment.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-bobbyqc |
| node | UW |
| cycle | C1 |
| title | MOCK: Bobby's first resazurin run, control vs heat-hardened seed at 20 and 36 C |
| assays | resazurin_runs;resazurin_reads;measurements |
| start_date | 2026-12-02 |
| end_date | 2026-12-02 |
| status | complete |
| contact_operator_id | BT |
| drive_folder | NA |
| notes | MOCK DATA: QC test upload with deliberate mistakes, corrected 2026-12-04 (v2 sheets, renamed exports) |

Experiment README: [README.md](../../../../data/UW/C1-UW-bobbyqc/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-UW-bobbyqc_v2.csv, plate_metadata_C1-UW-bobbyqc.csv, sizes_C1-UW-bobbyqc_v2.csv, sizes_C1-UW-bobbyqc.csv, temperature_C1-UW-bobbyqc_v2.csv, temperature_C1-UW-bobbyqc.csv | 10 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 40 | 1: 40 |
| resazurin_curve_features | processed | 80 | 1: 80 |
| resazurin_metabolism | processed | 200 | 1: 200 |
| resazurin_reads | processed | 240 | 1: 240 |
| resazurin_runs | processed | 2 | 9: 2 |
| resazurin_summary | processed | 40 | 1: 40 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261202-01 | 2026-12-02 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 9 |
| UW-RZ-20261202-02 | 2026-12-02 | 36 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 9 |

Required run fields still `NA` (the validator allows these only when the run is flagged 4 or 9):

| run_id | missing |
|---|---|
| UW-RZ-20261202-01 | gain |
| UW-RZ-20261202-02 | gain |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20261202-01 | none |
| UW-RZ-20261202-02 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png](data_report_C1-UW-bobbyqc_20261204_files/raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png)

## Incubation temperatures

From the temperature log: 40 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-bobbyqc.png](data_report_C1-UW-bobbyqc_20261204_files/temperature_by_run_C1-UW-bobbyqc.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261202-01 | 1 | 5 | 20 | 20 | 20.02 | 19.7 to 20.5 | 0.15 | ok |
| UW-RZ-20261202-02 | 1 | 5 | 20 | 36 | 35.97 | 35.6 to 36.3 | -0.1 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/temperature_summary_C1-UW-bobbyqc.csv).

## Quality control

2 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/qc_flagged_C1-UW-bobbyqc.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_runs | 9 | plates: 1 = P1; built from 5 export(s) started 20261202 (grid); no clock time in the ex... | 1 |
| resazurin_runs | 9 | plates: 2 = P1; built from 5 export(s) started 20261202 (grid); no clock time in the ex... | 1 |

## Results

Each animal's AUC of `metabolism`. 40 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `temp_c`, `treatment`, `family_id`.

![curves_mean_by_group_C1-UW-bobbyqc.png](data_report_C1-UW-bobbyqc_20261204_files/curves_mean_by_group_C1-UW-bobbyqc.png)

![auc_by_group_C1-UW-bobbyqc.png](data_report_C1-UW-bobbyqc_20261204_files/auc_by_group_C1-UW-bobbyqc.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 20 · treatment control · family_id C1-UW-F001 | 3 | 0.1009 | 0.1304 | 0.07529 | 0.062 | -0.005561 | 0.2464 |
| group | temp_c 20 · treatment control · family_id C1-UW-F002 | 3 | 0.1761 | 0.0619 | 0.03574 | 0.1945 | 0.1071 | 0.2267 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | 3 | 0.2054 | 0.06181 | 0.03569 | 0.2077 | 0.1425 | 0.2661 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | 3 | 0.131 | 0.02972 | 0.01716 | 0.1193 | 0.1089 | 0.1648 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | 2 | 0.1433 | 0.002711 | 0.001917 | 0.1433 | 0.1414 | 0.1452 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | 2 | 0.1323 | 0.04103 | 0.02901 | 0.1323 | 0.1033 | 0.1613 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | 2 | 0.1793 | 0.07533 | 0.05327 | 0.1793 | 0.1261 | 0.2326 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | 2 | 0.2093 | 0.04635 | 0.03277 | 0.2093 | 0.1765 | 0.2421 |
| group | temp_c 36 · treatment control · family_id C1-UW-F001 | 3 | 0.3297 | 0.05022 | 0.02899 | 0.3356 | 0.2769 | 0.3768 |
| group | temp_c 36 · treatment control · family_id C1-UW-F002 | 3 | 0.3166 | 0.01125 | 0.006496 | 0.3114 | 0.3089 | 0.3295 |
| group | temp_c 36 · treatment control · family_id C1-UW-F003 | 3 | 0.6332 | 0.152 | 0.08778 | 0.6975 | 0.4596 | 0.7425 |
| group | temp_c 36 · treatment control · family_id C1-UW-F004 | 3 | 0.5328 | 0.1664 | 0.0961 | 0.4785 | 0.4003 | 0.7196 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F001 | 2 | 0.2721 | 0.002958 | 0.002091 | 0.2721 | 0.27 | 0.2742 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F002 | 2 | 0.3419 | 0.04674 | 0.03305 | 0.3419 | 0.3088 | 0.3749 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F003 | 2 | 0.4734 | 0.0128 | 0.009047 | 0.4734 | 0.4643 | 0.4824 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F004 | 2 | 0.2223 | 0.07654 | 0.05412 | 0.2223 | 0.1682 | 0.2764 |
| temp_c | 20 | 20 | 0.1584 | 0.06814 | 0.01524 | 0.1533 | -0.005561 | 0.2661 |
| temp_c | 36 | 20 | 0.4028 | 0.159 | 0.03555 | 0.3553 | 0.1682 | 0.7425 |
| treatment | control | 24 | 0.3032 | 0.2016 | 0.04114 | 0.2715 | -0.005561 | 0.7425 |
| treatment | heat-hardened | 16 | 0.2467 | 0.1156 | 0.02891 | 0.2373 | 0.1033 | 0.4824 |
| family_id | C1-UW-F001 | 10 | 0.2123 | 0.1222 | 0.03863 | 0.2582 | -0.005561 | 0.3768 |
| family_id | C1-UW-F002 | 10 | 0.2426 | 0.09748 | 0.03083 | 0.2678 | 0.1033 | 0.3749 |
| family_id | C1-UW-F003 | 10 | 0.3821 | 0.2215 | 0.07003 | 0.3628 | 0.1261 | 0.7425 |
| family_id | C1-UW-F004 | 10 | 0.2855 | 0.1943 | 0.06146 | 0.2093 | 0.1089 | 0.7196 |

### ANOVA

Model: `y ~ temp_c + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | temp_c | 1 | 0.5972 | 0.5972 | 54.39 | <0.001 |
|  | treatment | 1 | 0.03065 | 0.03065 | 2.791 | 0.104 |
|  | family_id | 3 | 0.1644 | 0.05481 | 4.992 | 0.006 |
|  | Residuals | 34 | 0.3733 | 0.01098 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| temp_c | 36 | 20 | 0.2444 | <0.001 |
| treatment | heat-hardened | control | -0.0565 | 0.317 |
| family_id | C1-UW-F002 | C1-UW-F001 | 0.03037 | 1.000 |
| family_id | C1-UW-F003 | C1-UW-F001 | 0.1699 | 0.173 |
| family_id | C1-UW-F004 | C1-UW-F001 | 0.07318 | 0.999 |
| family_id | C1-UW-F003 | C1-UW-F002 | 0.1395 | 0.348 |
| family_id | C1-UW-F004 | C1-UW-F002 | 0.04282 | 1.000 |
| family_id | C1-UW-F004 | C1-UW-F003 | -0.09668 | 0.812 |
| group | temp_c 20 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.07516 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.1045 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.03005 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.04235 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.03135 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.07839 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.1084 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.2288 | 0.288 |
| group | temp_c 36 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.2157 | 0.444 |
| group | temp_c 36 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.5323 | <0.001 |
| group | temp_c 36 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.4319 | <0.001 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.1711 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.2409 | 0.444 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.3725 | 0.008 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.1214 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.02935 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.04511 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.03281 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.04381 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.003232 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.0332 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.1536 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.1405 | 1.000 |
| group | temp_c 36 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.4571 | <0.001 |
| group | temp_c 36 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.3567 | 0.003 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.09596 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.1658 | 1.000 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.2973 | 0.082 |
| group | temp_c 36 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.04619 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.07446 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.06216 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.07316 | 1.000 |

_... and 88 more rows (see the CSV)._

### Resazurin SOP checks

- **Group size (SOP 9.1, n = 20 per group where possible):** 4 of 4 group(s) have fewer than 20 animals: temp_c 20 · treatment control (12); temp_c 20 · treatment heat-hardened (8); temp_c 36 · treatment control (12); temp_c 36 · treatment heat-hardened (8).
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-bobbyqc/](../../../../outputs/analysis/UW/C1-UW-bobbyqc/README.md).

- [qc_flagged_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/qc_flagged_C1-UW-bobbyqc.csv)
- [runs_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/runs_C1-UW-bobbyqc.csv)
- [analysis_data_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/analysis_data_C1-UW-bobbyqc.csv)
- [auc_by_group_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/auc_by_group_C1-UW-bobbyqc.csv)
- [curve_features_by_group_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/curve_features_by_group_C1-UW-bobbyqc.csv)
- [trajectory_classes_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/trajectory_classes_C1-UW-bobbyqc.csv)
- [anova_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/anova_C1-UW-bobbyqc.csv)
- [pairwise_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/pairwise_C1-UW-bobbyqc.csv)
- [temperature_readings_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/temperature_readings_C1-UW-bobbyqc.csv)
- [temperature_summary_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/temperature_summary_C1-UW-bobbyqc.csv)
- [raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png)
- [curves_individual_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/curves_individual_C1-UW-bobbyqc.png)
- [curves_mean_by_group_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/curves_mean_by_group_C1-UW-bobbyqc.png)
- [auc_by_group_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/auc_by_group_C1-UW-bobbyqc.png)
- [auc_by_plate_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/auc_by_plate_C1-UW-bobbyqc.png)
- [temperature_by_run_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/temperature_by_run_C1-UW-bobbyqc.png)

## Data files used

- [data/UW/C1-UW-bobbyqc/processed/measurements_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/measurements_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_curve_features_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_curve_features_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_metabolism_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_metabolism_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_runs_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_runs_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_summary_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_summary_C1-UW-bobbyqc_20261202_v1.csv)

