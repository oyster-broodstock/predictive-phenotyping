# Data report: C1-UW-rzpilot

2026-12-23 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 6664514 + uncommitted changes

**C1-UW-rzpilot** (UW node) has 11 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271021), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.07196, p = 0.794; family_id F = 2.901, p = 0.059.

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
| UW-RZ-20271021-01 | 2027-10-21 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | 1 | Agilent BioTek Synergy HTX | Farm specific | Puget Sound | General excess | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20271021-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzpilot_20271021.png](data_report_C1-UW-rzpilot_20261223_files/raw_rfu_by_plate_C1-UW-rzpilot_20271021.png)

## Incubation temperatures

From the temperature log: 18 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261223_files/temperature_by_run_C1-UW-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20271021-01 | 1 | 5 | 18 | 20 | 20 | 19.7 to 20.5 | -0.18 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/temperature_summary_C1-UW-rzpilot.csv).

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261223_files/curves_mean_by_group_C1-UW-rzpilot.png)

![auc_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261223_files/auc_by_group_C1-UW-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F001 | 2 | 0.0259 | 0.002222 | 0.001572 | 0.0259 | 0.02433 | 0.02747 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F003 | 2 | 0.02762 | 0.0009685 | 0.0006848 | 0.02762 | 0.02694 | 0.02831 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F005 | 2 | 0.02154 | 0.00576 | 0.004073 | 0.02154 | 0.01747 | 0.02561 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F007 | 2 | 0.02388 | 0.005607 | 0.003965 | 0.02388 | 0.01992 | 0.02785 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F009 | 2 | 0.02783 | 0.0007048 | 0.0004983 | 0.02783 | 0.02733 | 0.02833 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F002 | 2 | 0.02037 | 0.002221 | 0.001571 | 0.02037 | 0.0188 | 0.02194 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F004 | 2 | 0.0209 | 0.007582 | 0.005362 | 0.0209 | 0.01554 | 0.02626 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F006 | 2 | 0.01909 | 0.005545 | 0.003921 | 0.01909 | 0.01517 | 0.02301 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F008 | 2 | 0.03145 | 0.0009802 | 0.0006931 | 0.03145 | 0.03076 | 0.03214 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F010 | 2 | 0.03248 | 0.002512 | 0.001777 | 0.03248 | 0.0307 | 0.03426 |
| priming_treatment | CTRL | 10 | 0.02535 | 0.003765 | 0.001191 | 0.02714 | 0.01747 | 0.02833 |
| priming_treatment | IMM-PIC-VIB | 10 | 0.02486 | 0.007006 | 0.002215 | 0.02463 | 0.01517 | 0.03426 |
| treatment | CTRL | 10 | 0.02535 | 0.003765 | 0.001191 | 0.02714 | 0.01747 | 0.02833 |
| treatment | IMM-PIC-VIB | 10 | 0.02486 | 0.007006 | 0.002215 | 0.02463 | 0.01517 | 0.03426 |
| family_id | C1-ARS-F001 | 2 | 0.0259 | 0.002222 | 0.001572 | 0.0259 | 0.02433 | 0.02747 |
| family_id | C1-ARS-F002 | 2 | 0.02037 | 0.002221 | 0.001571 | 0.02037 | 0.0188 | 0.02194 |
| family_id | C1-ARS-F003 | 2 | 0.02762 | 0.0009685 | 0.0006848 | 0.02762 | 0.02694 | 0.02831 |
| family_id | C1-ARS-F004 | 2 | 0.0209 | 0.007582 | 0.005362 | 0.0209 | 0.01554 | 0.02626 |
| family_id | C1-ARS-F005 | 2 | 0.02154 | 0.00576 | 0.004073 | 0.02154 | 0.01747 | 0.02561 |
| family_id | C1-ARS-F006 | 2 | 0.01909 | 0.005545 | 0.003921 | 0.01909 | 0.01517 | 0.02301 |
| family_id | C1-ARS-F007 | 2 | 0.02388 | 0.005607 | 0.003965 | 0.02388 | 0.01992 | 0.02785 |
| family_id | C1-ARS-F008 | 2 | 0.03145 | 0.0009802 | 0.0006931 | 0.03145 | 0.03076 | 0.03214 |
| family_id | C1-ARS-F009 | 2 | 0.02783 | 0.0007048 | 0.0004983 | 0.02783 | 0.02733 | 0.02833 |
| family_id | C1-ARS-F010 | 2 | 0.03248 | 0.002512 | 0.001777 | 0.03248 | 0.0307 | 0.03426 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000001234 | 0.000001234 | 0.07196 | 0.794 |
|  | family_id | 8 | 0.0003979 | 0.00004973 | 2.901 | 0.059 |
|  | Residuals | 10 | 0.0001714 | 0.00001714 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | -0.0004967 | 0.846 |
| treatment | IMM-PIC-VIB | CTRL | -0.0004967 | 0.846 |
| family_id | C1-ARS-F002 | C1-ARS-F001 | -0.005525 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F001 | 0.001724 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F001 | -0.005001 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F001 | -0.004359 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F001 | -0.006809 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F001 | -0.002017 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F001 | 0.005553 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F001 | 0.001934 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F001 | 0.006581 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F002 | 0.007248 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F002 | 0.0005232 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F002 | 0.001166 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F002 | -0.001285 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F002 | 0.003508 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F002 | 0.01108 | 0.954 |
| family_id | C1-ARS-F009 | C1-ARS-F002 | 0.007458 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F002 | 0.01211 | 0.654 |
| family_id | C1-ARS-F004 | C1-ARS-F003 | -0.006725 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F003 | -0.006082 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F003 | -0.008533 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F003 | -0.003741 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F003 | 0.003829 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F003 | 0.0002098 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F003 | 0.004857 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F004 | 0.0006428 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F004 | -0.001808 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F004 | 0.002985 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F004 | 0.01055 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F004 | 0.006935 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F004 | 0.01158 | 0.793 |
| family_id | C1-ARS-F006 | C1-ARS-F005 | -0.002451 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F005 | 0.002342 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F005 | 0.009912 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F005 | 0.006292 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F005 | 0.01094 | 0.986 |
| family_id | C1-ARS-F007 | C1-ARS-F006 | 0.004793 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F006 | 0.01236 | 0.602 |
| family_id | C1-ARS-F009 | C1-ARS-F006 | 0.008743 | 1.000 |

_... and 52 more rows (see the CSV)._

### Resazurin SOP checks

- **Group size (SOP 9.1, n = 20 per group where possible):** 2 of 2 group(s) have fewer than 20 animals: priming_treatment CTRL · treatment CTRL (10); priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB (10).
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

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

