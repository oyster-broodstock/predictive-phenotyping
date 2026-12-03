# Data report: C1-UW-rzpilot

2026-12-03 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0266bf5

**C1-UW-rzpilot** (UW node) has 11 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271021), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.07205, p = 0.794; family_id F = 2.899, p = 0.059.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rzpilot |
| node | UW |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary;samples;physiology |
| start_date | 2027-10-21 |
| end_date | 2027-10-21 |
| status | complete |
| contact_operator_id | UW-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/UW/C1-UW-rzpilot/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ | physiology, samples | plate_metadata_C1-UW-rzpilot_v2.csv, plate_metadata_C1-UW-rzpilot.csv, sizes_C1-UW-rzpilot.csv, temperature_C1-UW-rzpilot.csv | 5 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 20 | 1: 20 |
| resazurin_curve_features | processed | 40 | 1: 40 |
| resazurin_metabolism | processed | 100 | 1: 100 |
| resazurin_reads | processed | 120 | 1: 120 |
| resazurin_runs | processed | 1 | 2: 1 |
| resazurin_summary | processed | 20 | 1: 20 |
| physiology | raw | 36 | 1: 36 |
| samples | raw | 12 |  |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20271021-01 | 2027-10-21 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20271021-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzpilot_20271021.png](data_report_C1-UW-rzpilot_20261203_files/raw_rfu_by_plate_C1-UW-rzpilot_20271021.png)

## Incubation temperatures

From the temperature log: 18 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261203_files/temperature_by_run_C1-UW-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20271021-01 | 1 | 5 | 18 | 20 | 20 | 19.7 to 20.5 | -0.18 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/temperature_summary_C1-UW-rzpilot.csv).

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261203_files/curves_mean_by_group_C1-UW-rzpilot.png)

![auc_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261203_files/auc_by_group_C1-UW-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F001 | 2 | 0.02592 | 0.002227 | 0.001575 | 0.02592 | 0.02435 | 0.0275 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F003 | 2 | 0.02765 | 0.0009756 | 0.0006899 | 0.02765 | 0.02696 | 0.02834 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F005 | 2 | 0.02157 | 0.005763 | 0.004075 | 0.02157 | 0.01749 | 0.02564 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F007 | 2 | 0.02391 | 0.005611 | 0.003968 | 0.02391 | 0.01994 | 0.02788 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F009 | 2 | 0.02786 | 0.000703 | 0.0004971 | 0.02786 | 0.02736 | 0.02836 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F002 | 2 | 0.0204 | 0.00222 | 0.00157 | 0.0204 | 0.01883 | 0.02197 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F004 | 2 | 0.02092 | 0.007583 | 0.005362 | 0.02092 | 0.01556 | 0.02629 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F006 | 2 | 0.01912 | 0.005545 | 0.003921 | 0.01912 | 0.01519 | 0.02304 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F008 | 2 | 0.03148 | 0.0009757 | 0.0006899 | 0.03148 | 0.03079 | 0.03217 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F010 | 2 | 0.03251 | 0.002514 | 0.001778 | 0.03251 | 0.03073 | 0.03429 |
| priming_treatment | CTRL | 10 | 0.02538 | 0.003767 | 0.001191 | 0.02716 | 0.01749 | 0.02836 |
| priming_treatment | IMM-PIC-VIB | 10 | 0.02489 | 0.007006 | 0.002215 | 0.02466 | 0.01519 | 0.03429 |
| treatment | CTRL | 10 | 0.02538 | 0.003767 | 0.001191 | 0.02716 | 0.01749 | 0.02836 |
| treatment | IMM-PIC-VIB | 10 | 0.02489 | 0.007006 | 0.002215 | 0.02466 | 0.01519 | 0.03429 |
| family_id | C1-ARS-F001 | 2 | 0.02592 | 0.002227 | 0.001575 | 0.02592 | 0.02435 | 0.0275 |
| family_id | C1-ARS-F002 | 2 | 0.0204 | 0.00222 | 0.00157 | 0.0204 | 0.01883 | 0.02197 |
| family_id | C1-ARS-F003 | 2 | 0.02765 | 0.0009756 | 0.0006899 | 0.02765 | 0.02696 | 0.02834 |
| family_id | C1-ARS-F004 | 2 | 0.02092 | 0.007583 | 0.005362 | 0.02092 | 0.01556 | 0.02629 |
| family_id | C1-ARS-F005 | 2 | 0.02157 | 0.005763 | 0.004075 | 0.02157 | 0.01749 | 0.02564 |
| family_id | C1-ARS-F006 | 2 | 0.01912 | 0.005545 | 0.003921 | 0.01912 | 0.01519 | 0.02304 |
| family_id | C1-ARS-F007 | 2 | 0.02391 | 0.005611 | 0.003968 | 0.02391 | 0.01994 | 0.02788 |
| family_id | C1-ARS-F008 | 2 | 0.03148 | 0.0009757 | 0.0006899 | 0.03148 | 0.03079 | 0.03217 |
| family_id | C1-ARS-F009 | 2 | 0.02786 | 0.000703 | 0.0004971 | 0.02786 | 0.02736 | 0.02836 |
| family_id | C1-ARS-F010 | 2 | 0.03251 | 0.002514 | 0.001778 | 0.03251 | 0.03073 | 0.03429 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000001236 | 0.000001236 | 0.07205 | 0.794 |
|  | family_id | 8 | 0.0003979 | 0.00004973 | 2.899 | 0.059 |
|  | Residuals | 10 | 0.0001716 | 0.00001716 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | -0.0004972 | 0.846 |
| treatment | IMM-PIC-VIB | CTRL | -0.0004972 | 0.846 |
| family_id | C1-ARS-F002 | C1-ARS-F001 | -0.00552 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F001 | 0.001728 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F001 | -0.005 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F001 | -0.004358 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F001 | -0.006809 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F001 | -0.002013 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F001 | 0.005553 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F001 | 0.001936 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F001 | 0.006583 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F002 | 0.007249 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F002 | 0.00052 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F002 | 0.001162 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F002 | -0.001289 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F002 | 0.003507 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F002 | 0.01107 | 0.957 |
| family_id | C1-ARS-F009 | C1-ARS-F002 | 0.007456 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F002 | 0.0121 | 0.655 |
| family_id | C1-ARS-F004 | C1-ARS-F003 | -0.006728 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F003 | -0.006086 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F003 | -0.008538 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F003 | -0.003741 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F003 | 0.003825 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F003 | 0.0002073 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F003 | 0.004855 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F004 | 0.000642 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F004 | -0.001809 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F004 | 0.002987 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F004 | 0.01055 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F004 | 0.006936 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F004 | 0.01158 | 0.794 |
| family_id | C1-ARS-F006 | C1-ARS-F005 | -0.002451 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F005 | 0.002345 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F005 | 0.009911 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F005 | 0.006294 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F005 | 0.01094 | 0.987 |
| family_id | C1-ARS-F007 | C1-ARS-F006 | 0.004796 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F006 | 0.01236 | 0.603 |
| family_id | C1-ARS-F009 | C1-ARS-F006 | 0.008745 | 1.000 |

_... and 52 more rows (see the CSV)._

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-rzpilot/](../../../../outputs/analysis/UW/C1-UW-rzpilot/README.md).

- [runs_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/runs_C1-UW-rzpilot.csv)
- [analysis_data_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/analysis_data_C1-UW-rzpilot.csv)
- [auc_by_group_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/auc_by_group_C1-UW-rzpilot.csv)
- [curve_features_by_group_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/curve_features_by_group_C1-UW-rzpilot.csv)
- [trajectory_classes_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/trajectory_classes_C1-UW-rzpilot.csv)
- [anova_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/anova_C1-UW-rzpilot.csv)
- [pairwise_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/pairwise_C1-UW-rzpilot.csv)
- [temperature_readings_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/temperature_readings_C1-UW-rzpilot.csv)
- [temperature_summary_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/temperature_summary_C1-UW-rzpilot.csv)
- [raw_rfu_by_plate_C1-UW-rzpilot_20271021.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/raw_rfu_by_plate_C1-UW-rzpilot_20271021.png)
- [curves_individual_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/curves_individual_C1-UW-rzpilot.png)
- [curves_mean_by_group_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/curves_mean_by_group_C1-UW-rzpilot.png)
- [auc_by_group_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/auc_by_group_C1-UW-rzpilot.png)
- [auc_by_plate_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/auc_by_plate_C1-UW-rzpilot.png)
- [temperature_by_run_C1-UW-rzpilot.png](../../../../outputs/analysis/UW/C1-UW-rzpilot/figures/temperature_by_run_C1-UW-rzpilot.png)

## Data files used

- [data/UW/C1-UW-rzpilot/processed/measurements_C1-UW-rzpilot_20271021_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/measurements_C1-UW-rzpilot_20271021_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_curve_features_C1-UW-rzpilot_20271021_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_curve_features_C1-UW-rzpilot_20271021_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_metabolism_C1-UW-rzpilot_20271021_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_metabolism_C1-UW-rzpilot_20271021_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_reads_C1-UW-rzpilot_20271021_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_reads_C1-UW-rzpilot_20271021_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_runs_C1-UW-rzpilot_20271021_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_runs_C1-UW-rzpilot_20271021_v1.csv)
- [data/UW/C1-UW-rzpilot/processed/resazurin_summary_C1-UW-rzpilot_20271021_v1.csv](../../../../data/UW/C1-UW-rzpilot/processed/resazurin_summary_C1-UW-rzpilot_20271021_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/physiology_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/physiology_C1-UW-rzpilot_20271101_v1.csv)
- [data/UW/C1-UW-rzpilot/raw/samples_C1-UW-rzpilot_20271101_v1.csv](../../../../data/UW/C1-UW-rzpilot/raw/samples_C1-UW-rzpilot_20271101_v1.csv)

