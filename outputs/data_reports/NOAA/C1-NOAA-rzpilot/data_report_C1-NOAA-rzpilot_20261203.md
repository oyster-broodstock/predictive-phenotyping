# Data report: C1-NOAA-rzpilot

2026-12-03 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0266bf5

**C1-NOAA-rzpilot** (NOAA node) has 11 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271023), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.638, p = 0.443; family_id F = 0.299, p = 0.950.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-NOAA-rzpilot |
| node | NOAA |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary;samples;physiology |
| start_date | 2027-10-23 |
| end_date | 2027-10-23 |
| status | complete |
| contact_operator_id | NOAA-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/NOAA/C1-NOAA-rzpilot/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ | physiology, samples | plate_metadata_C1-NOAA-rzpilot_v2.csv, plate_metadata_C1-NOAA-rzpilot.csv, sizes_C1-NOAA-rzpilot.csv, temperature_C1-NOAA-rzpilot.csv | 5 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 20 | 1: 20 |
| resazurin_curve_features | processed | 40 | 1: 40 |
| resazurin_metabolism | processed | 100 | 1: 100 |
| resazurin_reads | processed | 120 | 1: 120 |
| resazurin_runs | processed | 1 | 2: 1 |
| resazurin_summary | processed | 20 | 1: 20 |
| physiology | raw | 36 | 1: 35, 4: 1 |
| samples | raw | 12 |  |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NOAA-RZ-20271023-01 | 2027-10-23 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| NOAA-RZ-20271023-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-NOAA-rzpilot_20271023.png](data_report_C1-NOAA-rzpilot_20261203_files/raw_rfu_by_plate_C1-NOAA-rzpilot_20271023.png)

## Incubation temperatures

From the temperature log: 20 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-NOAA-rzpilot.png](data_report_C1-NOAA-rzpilot_20261203_files/temperature_by_run_C1-NOAA-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| NOAA-RZ-20271023-01 | 1 | 5 | 20 | 20 | 19.94 | 19.2 to 20.6 | -0.38 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/temperature_summary_C1-NOAA-rzpilot.csv).

## Quality control

1 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/qc_flagged_C1-NOAA-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| physiology | 4 | MOCK DATA; standard curve failed, value unusable | 1 |

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-NOAA-rzpilot.png](data_report_C1-NOAA-rzpilot_20261203_files/curves_mean_by_group_C1-NOAA-rzpilot.png)

![auc_by_group_C1-NOAA-rzpilot.png](data_report_C1-NOAA-rzpilot_20261203_files/auc_by_group_C1-NOAA-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F001 | 2 | 0.02446 | 0.0003346 | 0.0002366 | 0.02446 | 0.02422 | 0.0247 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F003 | 2 | 0.02531 | 0.0005192 | 0.0003671 | 0.02531 | 0.02495 | 0.02568 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F005 | 2 | 0.01996 | 0.009507 | 0.006722 | 0.01996 | 0.01324 | 0.02668 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F007 | 2 | 0.02521 | 0.004759 | 0.003365 | 0.02521 | 0.02184 | 0.02857 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F009 | 2 | 0.02376 | 0.002612 | 0.001847 | 0.02376 | 0.02192 | 0.02561 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F002 | 2 | 0.02926 | 0.007065 | 0.004996 | 0.02926 | 0.02427 | 0.03426 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F004 | 2 | 0.02509 | 0.01604 | 0.01134 | 0.02509 | 0.01375 | 0.03643 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F006 | 2 | 0.02828 | 0.005236 | 0.003703 | 0.02828 | 0.02457 | 0.03198 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F008 | 2 | 0.02798 | 0.001328 | 0.0009389 | 0.02798 | 0.02704 | 0.02892 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F010 | 2 | 0.0211 | 0.008569 | 0.006059 | 0.0211 | 0.01504 | 0.02716 |
| priming_treatment | CTRL | 10 | 0.02374 | 0.004204 | 0.001329 | 0.02482 | 0.01324 | 0.02857 |
| priming_treatment | IMM-PIC-VIB | 10 | 0.02634 | 0.007436 | 0.002351 | 0.0271 | 0.01375 | 0.03643 |
| treatment | CTRL | 10 | 0.02374 | 0.004204 | 0.001329 | 0.02482 | 0.01324 | 0.02857 |
| treatment | IMM-PIC-VIB | 10 | 0.02634 | 0.007436 | 0.002351 | 0.0271 | 0.01375 | 0.03643 |
| family_id | C1-ARS-F001 | 2 | 0.02446 | 0.0003346 | 0.0002366 | 0.02446 | 0.02422 | 0.0247 |
| family_id | C1-ARS-F002 | 2 | 0.02926 | 0.007065 | 0.004996 | 0.02926 | 0.02427 | 0.03426 |
| family_id | C1-ARS-F003 | 2 | 0.02531 | 0.0005192 | 0.0003671 | 0.02531 | 0.02495 | 0.02568 |
| family_id | C1-ARS-F004 | 2 | 0.02509 | 0.01604 | 0.01134 | 0.02509 | 0.01375 | 0.03643 |
| family_id | C1-ARS-F005 | 2 | 0.01996 | 0.009507 | 0.006722 | 0.01996 | 0.01324 | 0.02668 |
| family_id | C1-ARS-F006 | 2 | 0.02828 | 0.005236 | 0.003703 | 0.02828 | 0.02457 | 0.03198 |
| family_id | C1-ARS-F007 | 2 | 0.02521 | 0.004759 | 0.003365 | 0.02521 | 0.02184 | 0.02857 |
| family_id | C1-ARS-F008 | 2 | 0.02798 | 0.001328 | 0.0009389 | 0.02798 | 0.02704 | 0.02892 |
| family_id | C1-ARS-F009 | 2 | 0.02376 | 0.002612 | 0.001847 | 0.02376 | 0.02192 | 0.02561 |
| family_id | C1-ARS-F010 | 2 | 0.0211 | 0.008569 | 0.006059 | 0.0211 | 0.01504 | 0.02716 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.00003381 | 0.00003381 | 0.638 | 0.443 |
|  | family_id | 8 | 0.0001267 | 0.00001584 | 0.299 | 0.950 |
|  | Residuals | 10 | 0.00053 | 0.000053 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | 0.0026 | 0.348 |
| treatment | IMM-PIC-VIB | CTRL | 0.0026 | 0.348 |
| family_id | C1-ARS-F002 | C1-ARS-F001 | 0.004802 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F001 | 0.0008558 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F001 | 0.0006271 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F001 | -0.004497 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F001 | 0.003816 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F001 | 0.0007471 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F001 | 0.003521 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F001 | -0.0006961 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F001 | -0.003355 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F002 | -0.003946 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F002 | -0.004175 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F002 | -0.009299 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F002 | -0.0009858 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F002 | -0.004055 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F002 | -0.001281 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F002 | -0.005498 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F002 | -0.008157 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F003 | -0.0002287 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F003 | -0.005353 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F003 | 0.002961 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F003 | -0.0001087 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F003 | 0.002665 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F003 | -0.001552 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F003 | -0.004211 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F004 | -0.005124 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F004 | 0.003189 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F004 | 0.00012 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F004 | 0.002894 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F004 | -0.001323 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F004 | -0.003982 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F005 | 0.008313 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F005 | 0.005244 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F005 | 0.008018 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F005 | 0.003801 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F005 | 0.001142 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F006 | -0.003069 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F006 | -0.0002952 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F006 | -0.004512 | 1.000 |

_... and 52 more rows (see the CSV)._

## All outputs

Tables and figures for the current data are in [outputs/analysis/NOAA/C1-NOAA-rzpilot/](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/README.md).

- [qc_flagged_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/qc_flagged_C1-NOAA-rzpilot.csv)
- [runs_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/runs_C1-NOAA-rzpilot.csv)
- [analysis_data_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/analysis_data_C1-NOAA-rzpilot.csv)
- [auc_by_group_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/auc_by_group_C1-NOAA-rzpilot.csv)
- [curve_features_by_group_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/curve_features_by_group_C1-NOAA-rzpilot.csv)
- [trajectory_classes_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/trajectory_classes_C1-NOAA-rzpilot.csv)
- [anova_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/anova_C1-NOAA-rzpilot.csv)
- [pairwise_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/pairwise_C1-NOAA-rzpilot.csv)
- [temperature_readings_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/temperature_readings_C1-NOAA-rzpilot.csv)
- [temperature_summary_C1-NOAA-rzpilot.csv](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/tables/temperature_summary_C1-NOAA-rzpilot.csv)
- [raw_rfu_by_plate_C1-NOAA-rzpilot_20271023.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/raw_rfu_by_plate_C1-NOAA-rzpilot_20271023.png)
- [curves_individual_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/curves_individual_C1-NOAA-rzpilot.png)
- [curves_mean_by_group_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/curves_mean_by_group_C1-NOAA-rzpilot.png)
- [auc_by_group_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/auc_by_group_C1-NOAA-rzpilot.png)
- [auc_by_plate_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/auc_by_plate_C1-NOAA-rzpilot.png)
- [temperature_by_run_C1-NOAA-rzpilot.png](../../../../outputs/analysis/NOAA/C1-NOAA-rzpilot/figures/temperature_by_run_C1-NOAA-rzpilot.png)

## Data files used

- [data/NOAA/C1-NOAA-rzpilot/processed/measurements_C1-NOAA-rzpilot_20271023_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/measurements_C1-NOAA-rzpilot_20271023_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_curve_features_C1-NOAA-rzpilot_20271023_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_curve_features_C1-NOAA-rzpilot_20271023_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_metabolism_C1-NOAA-rzpilot_20271023_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_metabolism_C1-NOAA-rzpilot_20271023_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_reads_C1-NOAA-rzpilot_20271023_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_reads_C1-NOAA-rzpilot_20271023_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_runs_C1-NOAA-rzpilot_20271023_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_runs_C1-NOAA-rzpilot_20271023_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/processed/resazurin_summary_C1-NOAA-rzpilot_20271023_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/processed/resazurin_summary_C1-NOAA-rzpilot_20271023_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/physiology_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/physiology_C1-NOAA-rzpilot_20271101_v1.csv)
- [data/NOAA/C1-NOAA-rzpilot/raw/samples_C1-NOAA-rzpilot_20271101_v1.csv](../../../../data/NOAA/C1-NOAA-rzpilot/raw/samples_C1-NOAA-rzpilot_20271101_v1.csv)

