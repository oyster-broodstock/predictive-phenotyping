# Data report: C1-ARS-rzpilot

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 39d8700 + uncommitted changes

**C1-ARS-rzpilot** (ARS node) has 9 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271022), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.1795, p = 0.681; family_id F = 0.9664, p = 0.510.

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

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-ARS-rzpilot_v2.csv, plate_metadata_C1-ARS-rzpilot.csv, sizes_C1-ARS-rzpilot.csv, temperature_C1-ARS-rzpilot.csv | 5 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 20 | 1: 20 |
| resazurin_curve_features | processed | 40 | 1: 40 |
| resazurin_metabolism | processed | 100 | 1: 100 |
| resazurin_reads | processed | 120 | 1: 120 |
| resazurin_runs | processed | 1 | 2: 1 |
| resazurin_summary | processed | 20 | 1: 20 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ARS-RZ-20271022-01 | 2027-10-22 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| ARS-RZ-20271022-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-ARS-rzpilot_20271022.png](data_report_C1-ARS-rzpilot_20261204_files/raw_rfu_by_plate_C1-ARS-rzpilot_20271022.png)

## Incubation temperatures

From the temperature log: 17 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261204_files/temperature_by_run_C1-ARS-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| ARS-RZ-20271022-01 | 1 | 5 | 17 | 20 | 19.93 | 19.3 to 20.5 | -0.3 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/temperature_summary_C1-ARS-rzpilot.csv).

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261204_files/curves_mean_by_group_C1-ARS-rzpilot.png)

![auc_by_group_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261204_files/auc_by_group_C1-ARS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F001 | 2 | 0.02404 | 0.009297 | 0.006574 | 0.02404 | 0.01747 | 0.03062 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F003 | 2 | 0.01726 | 0.0007425 | 0.000525 | 0.01726 | 0.01673 | 0.01778 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F005 | 2 | 0.02205 | 0.005286 | 0.003738 | 0.02205 | 0.01831 | 0.02578 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F007 | 2 | 0.03108 | 0.006579 | 0.004652 | 0.03108 | 0.02643 | 0.03573 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F009 | 2 | 0.02503 | 0.002465 | 0.001743 | 0.02503 | 0.02328 | 0.02677 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F002 | 2 | 0.03274 | 0.008492 | 0.006005 | 0.03274 | 0.02674 | 0.03875 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F004 | 2 | 0.01878 | 0.01224 | 0.008654 | 0.01878 | 0.01013 | 0.02744 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F006 | 2 | 0.02226 | 0.008153 | 0.005765 | 0.02226 | 0.01649 | 0.02802 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F008 | 2 | 0.02742 | 0.008498 | 0.006009 | 0.02742 | 0.02141 | 0.03343 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F010 | 2 | 0.02527 | 0.004878 | 0.00345 | 0.02527 | 0.02182 | 0.02872 |
| priming_treatment | CTRL | 10 | 0.02389 | 0.006369 | 0.002014 | 0.02453 | 0.01673 | 0.03573 |
| priming_treatment | IMM-PIC-VIB | 10 | 0.02529 | 0.008217 | 0.002599 | 0.02709 | 0.01013 | 0.03875 |
| treatment | CTRL | 10 | 0.02389 | 0.006369 | 0.002014 | 0.02453 | 0.01673 | 0.03573 |
| treatment | IMM-PIC-VIB | 10 | 0.02529 | 0.008217 | 0.002599 | 0.02709 | 0.01013 | 0.03875 |
| family_id | C1-ARS-F001 | 2 | 0.02404 | 0.009297 | 0.006574 | 0.02404 | 0.01747 | 0.03062 |
| family_id | C1-ARS-F002 | 2 | 0.03274 | 0.008492 | 0.006005 | 0.03274 | 0.02674 | 0.03875 |
| family_id | C1-ARS-F003 | 2 | 0.01726 | 0.0007425 | 0.000525 | 0.01726 | 0.01673 | 0.01778 |
| family_id | C1-ARS-F004 | 2 | 0.01878 | 0.01224 | 0.008654 | 0.01878 | 0.01013 | 0.02744 |
| family_id | C1-ARS-F005 | 2 | 0.02205 | 0.005286 | 0.003738 | 0.02205 | 0.01831 | 0.02578 |
| family_id | C1-ARS-F006 | 2 | 0.02226 | 0.008153 | 0.005765 | 0.02226 | 0.01649 | 0.02802 |
| family_id | C1-ARS-F007 | 2 | 0.03108 | 0.006579 | 0.004652 | 0.03108 | 0.02643 | 0.03573 |
| family_id | C1-ARS-F008 | 2 | 0.02742 | 0.008498 | 0.006009 | 0.02742 | 0.02141 | 0.03343 |
| family_id | C1-ARS-F009 | 2 | 0.02503 | 0.002465 | 0.001743 | 0.02503 | 0.02328 | 0.02677 |
| family_id | C1-ARS-F010 | 2 | 0.02527 | 0.004878 | 0.00345 | 0.02527 | 0.02182 | 0.02872 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000009849 | 0.000009849 | 0.1795 | 0.681 |
|  | family_id | 8 | 0.0004242 | 0.00005302 | 0.9664 | 0.510 |
|  | Residuals | 10 | 0.0005487 | 0.00005487 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | 0.001404 | 0.675 |
| treatment | IMM-PIC-VIB | CTRL | 0.001404 | 0.675 |
| family_id | C1-ARS-F002 | C1-ARS-F001 | 0.008702 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F001 | -0.006784 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F001 | -0.00526 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F001 | -0.001996 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F001 | -0.001786 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F001 | 0.007039 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F001 | 0.003381 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F001 | 0.0009843 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F001 | 0.001225 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F002 | -0.01549 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F002 | -0.01396 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F002 | -0.0107 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F002 | -0.01049 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F002 | -0.001663 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F002 | -0.005321 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F002 | -0.007718 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F002 | -0.007478 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F003 | 0.001524 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F003 | 0.004788 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F003 | 0.004998 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F003 | 0.01382 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F003 | 0.01016 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F003 | 0.007768 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F003 | 0.008009 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F004 | 0.003264 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F004 | 0.003474 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F004 | 0.0123 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F004 | 0.008641 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F004 | 0.006244 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F004 | 0.006485 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F005 | 0.0002095 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F005 | 0.009035 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F005 | 0.005376 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F005 | 0.00298 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F005 | 0.00322 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F006 | 0.008825 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F006 | 0.005167 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F006 | 0.00277 | 1.000 |

_... and 52 more rows (see the CSV)._

### Resazurin SOP checks

- **Group size (SOP 9.1, n = 20 per group where possible):** 2 of 2 group(s) have fewer than 20 animals: priming_treatment CTRL · treatment CTRL (10); priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB (10).
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/ARS/C1-ARS-rzpilot/](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/README.md).

- [runs_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/runs_C1-ARS-rzpilot.csv)
- [analysis_data_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/analysis_data_C1-ARS-rzpilot.csv)
- [auc_by_group_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/auc_by_group_C1-ARS-rzpilot.csv)
- [curve_features_by_group_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/curve_features_by_group_C1-ARS-rzpilot.csv)
- [trajectory_classes_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/trajectory_classes_C1-ARS-rzpilot.csv)
- [anova_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/anova_C1-ARS-rzpilot.csv)
- [pairwise_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/pairwise_C1-ARS-rzpilot.csv)
- [temperature_readings_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/temperature_readings_C1-ARS-rzpilot.csv)
- [temperature_summary_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/temperature_summary_C1-ARS-rzpilot.csv)
- [raw_rfu_by_plate_C1-ARS-rzpilot_20271022.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/raw_rfu_by_plate_C1-ARS-rzpilot_20271022.png)
- [curves_individual_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/curves_individual_C1-ARS-rzpilot.png)
- [curves_mean_by_group_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/curves_mean_by_group_C1-ARS-rzpilot.png)
- [auc_by_group_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/auc_by_group_C1-ARS-rzpilot.png)
- [auc_by_plate_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/auc_by_plate_C1-ARS-rzpilot.png)
- [temperature_by_run_C1-ARS-rzpilot.png](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/figures/temperature_by_run_C1-ARS-rzpilot.png)

## Data files used

- [data/ARS/C1-ARS-rzpilot/processed/measurements_C1-ARS-rzpilot_20271022_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/measurements_C1-ARS-rzpilot_20271022_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_curve_features_C1-ARS-rzpilot_20271022_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_curve_features_C1-ARS-rzpilot_20271022_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_metabolism_C1-ARS-rzpilot_20271022_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_metabolism_C1-ARS-rzpilot_20271022_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_reads_C1-ARS-rzpilot_20271022_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_reads_C1-ARS-rzpilot_20271022_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_runs_C1-ARS-rzpilot_20271022_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_runs_C1-ARS-rzpilot_20271022_v1.csv)
- [data/ARS/C1-ARS-rzpilot/processed/resazurin_summary_C1-ARS-rzpilot_20271022_v1.csv](../../../../data/ARS/C1-ARS-rzpilot/processed/resazurin_summary_C1-ARS-rzpilot_20271022_v1.csv)

