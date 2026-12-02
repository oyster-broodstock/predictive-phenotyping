# Data report: C1-UW-rzpilot

2026-12-02 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0a89534

**C1-UW-rzpilot** (UW node) has 10 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271021), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 1 warning(s) for this experiment. ANOVA on AUC (metabolism): treatment F = 0.03907, p = 0.846.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-rzpilot |
| node | UW |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary;samples;physiology |
| start_date | 10/21/27 |
| end_date | 10/21/27 |
| status | complete |
| contact_operator_id | UW-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/UW/C1-UW-rzpilot/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ | physiology, samples | plate_metadata_C1-UW-rzpilot.csv, sizes_C1-UW-rzpilot.csv, temperature_C1-UW-rzpilot.csv | 5 |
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

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/UW/C1-UW-rzpilot/processed/resazurin_runs_C1-UW-rzpilot_20271021_v1.csv | 2 | run_date | run_date is outside the experiment's start/end dates in metadata/experiments.csv |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20271021-01 | 2027-10-21 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | UW-OP04 | UW-PR01 | 2 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20271021-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-rzpilot_20271021.png](data_report_C1-UW-rzpilot_20261202_files/raw_rfu_by_plate_C1-UW-rzpilot_20271021.png)

## Incubation temperatures

From the temperature log: 18 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261202_files/temperature_by_run_C1-UW-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20271021-01 | 1 | 5 | 18 | 20 | 20 | 19.7 to 20.5 | -0.18 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-UW-rzpilot.csv](../../../../outputs/analysis/UW/C1-UW-rzpilot/tables/temperature_summary_C1-UW-rzpilot.csv).

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `treatment`, `priming_treatment`.

![curves_mean_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261202_files/curves_mean_by_group_C1-UW-rzpilot.png)

![auc_by_group_C1-UW-rzpilot.png](data_report_C1-UW-rzpilot_20261202_files/auc_by_group_C1-UW-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | treatment CTRL · priming_treatment CTRL | 10 | 0.02538 | 0.003767 | 0.001191 | 0.02716 | 0.01749 | 0.02836 |
| group | treatment IMM-PIC-VIB · priming_treatment IMM-PIC-VIB | 10 | 0.02489 | 0.007006 | 0.002215 | 0.02466 | 0.01519 | 0.03429 |
| treatment | CTRL | 10 | 0.02538 | 0.003767 | 0.001191 | 0.02716 | 0.01749 | 0.02836 |
| treatment | IMM-PIC-VIB | 10 | 0.02489 | 0.007006 | 0.002215 | 0.02466 | 0.01519 | 0.03429 |
| priming_treatment | CTRL | 10 | 0.02538 | 0.003767 | 0.001191 | 0.02716 | 0.01749 | 0.02836 |
| priming_treatment | IMM-PIC-VIB | 10 | 0.02489 | 0.007006 | 0.002215 | 0.02466 | 0.01519 | 0.03429 |

### ANOVA

Model: `y ~ treatment * priming_treatment`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | treatment | 1 | 0.000001236 | 0.000001236 | 0.03907 | 0.846 |
|  | Residuals | 18 | 0.0005694 | 0.00003163 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| treatment | IMM-PIC-VIB | CTRL | -0.0004972 | 0.846 |
| priming_treatment | IMM-PIC-VIB | CTRL | -0.0004972 | 0.846 |
| group | treatment IMM-PIC-VIB · priming_treatment IMM-PIC-VIB | treatment CTRL · priming_treatment CTRL | -0.0004972 | 0.846 |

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

