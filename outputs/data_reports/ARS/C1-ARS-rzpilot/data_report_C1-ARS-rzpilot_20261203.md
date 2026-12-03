# Data report: C1-ARS-rzpilot

2026-12-03 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0266bf5

**C1-ARS-rzpilot** (ARS node) has 9 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271022), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.179, p = 0.681; family_id F = 0.9663, p = 0.510.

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

![raw_rfu_by_plate_C1-ARS-rzpilot_20271022.png](data_report_C1-ARS-rzpilot_20261203_files/raw_rfu_by_plate_C1-ARS-rzpilot_20271022.png)

## Incubation temperatures

From the temperature log: 17 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261203_files/temperature_by_run_C1-ARS-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| ARS-RZ-20271022-01 | 1 | 5 | 17 | 20 | 19.93 | 19.3 to 20.5 | -0.3 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-ARS-rzpilot.csv](../../../../outputs/analysis/ARS/C1-ARS-rzpilot/tables/temperature_summary_C1-ARS-rzpilot.csv).

## Quality control

No records are flagged 3 (suspect), 4 (fail) or 9 (missing).

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261203_files/curves_mean_by_group_C1-ARS-rzpilot.png)

![auc_by_group_C1-ARS-rzpilot.png](data_report_C1-ARS-rzpilot_20261203_files/auc_by_group_C1-ARS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F001 | 2 | 0.02406 | 0.009296 | 0.006573 | 0.02406 | 0.01748 | 0.03063 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F003 | 2 | 0.01728 | 0.0007435 | 0.0005257 | 0.01728 | 0.01675 | 0.0178 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F005 | 2 | 0.02206 | 0.005286 | 0.003738 | 0.02206 | 0.01832 | 0.0258 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F007 | 2 | 0.0311 | 0.00658 | 0.004653 | 0.0311 | 0.02645 | 0.03575 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-ARS-F009 | 2 | 0.02504 | 0.002465 | 0.001743 | 0.02504 | 0.0233 | 0.02679 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F002 | 2 | 0.03276 | 0.008492 | 0.006005 | 0.03276 | 0.02675 | 0.03876 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F004 | 2 | 0.0188 | 0.01224 | 0.008654 | 0.0188 | 0.01014 | 0.02745 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F006 | 2 | 0.02227 | 0.008154 | 0.005766 | 0.02227 | 0.0165 | 0.02804 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F008 | 2 | 0.02744 | 0.008498 | 0.006009 | 0.02744 | 0.02143 | 0.03345 |
| group | priming_treatment IMM-PIC-VIB · treatment IMM-PIC-VIB · family_id C1-ARS-F010 | 2 | 0.02528 | 0.004882 | 0.003452 | 0.02528 | 0.02183 | 0.02873 |
| priming_treatment | CTRL | 10 | 0.02391 | 0.006369 | 0.002014 | 0.02455 | 0.01675 | 0.03575 |
| priming_treatment | IMM-PIC-VIB | 10 | 0.02531 | 0.008218 | 0.002599 | 0.0271 | 0.01014 | 0.03876 |
| treatment | CTRL | 10 | 0.02391 | 0.006369 | 0.002014 | 0.02455 | 0.01675 | 0.03575 |
| treatment | IMM-PIC-VIB | 10 | 0.02531 | 0.008218 | 0.002599 | 0.0271 | 0.01014 | 0.03876 |
| family_id | C1-ARS-F001 | 2 | 0.02406 | 0.009296 | 0.006573 | 0.02406 | 0.01748 | 0.03063 |
| family_id | C1-ARS-F002 | 2 | 0.03276 | 0.008492 | 0.006005 | 0.03276 | 0.02675 | 0.03876 |
| family_id | C1-ARS-F003 | 2 | 0.01728 | 0.0007435 | 0.0005257 | 0.01728 | 0.01675 | 0.0178 |
| family_id | C1-ARS-F004 | 2 | 0.0188 | 0.01224 | 0.008654 | 0.0188 | 0.01014 | 0.02745 |
| family_id | C1-ARS-F005 | 2 | 0.02206 | 0.005286 | 0.003738 | 0.02206 | 0.01832 | 0.0258 |
| family_id | C1-ARS-F006 | 2 | 0.02227 | 0.008154 | 0.005766 | 0.02227 | 0.0165 | 0.02804 |
| family_id | C1-ARS-F007 | 2 | 0.0311 | 0.00658 | 0.004653 | 0.0311 | 0.02645 | 0.03575 |
| family_id | C1-ARS-F008 | 2 | 0.02744 | 0.008498 | 0.006009 | 0.02744 | 0.02143 | 0.03345 |
| family_id | C1-ARS-F009 | 2 | 0.02504 | 0.002465 | 0.001743 | 0.02504 | 0.0233 | 0.02679 |
| family_id | C1-ARS-F010 | 2 | 0.02528 | 0.004882 | 0.003452 | 0.02528 | 0.02183 | 0.02873 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.000009822 | 0.000009822 | 0.179 | 0.681 |
|  | family_id | 8 | 0.0004242 | 0.00005302 | 0.9663 | 0.510 |
|  | Residuals | 10 | 0.0005487 | 0.00005487 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | IMM-PIC-VIB | CTRL | 0.001402 | 0.675 |
| treatment | IMM-PIC-VIB | CTRL | 0.001402 | 0.675 |
| family_id | C1-ARS-F002 | C1-ARS-F001 | 0.008701 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F001 | -0.006781 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F001 | -0.005261 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F001 | -0.001996 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F001 | -0.001787 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F001 | 0.007042 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F001 | 0.00338 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F001 | 0.0009867 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F001 | 0.001226 | 1.000 |
| family_id | C1-ARS-F003 | C1-ARS-F002 | -0.01548 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F002 | -0.01396 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F002 | -0.0107 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F002 | -0.01049 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F002 | -0.00166 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F002 | -0.005321 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F002 | -0.007715 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F002 | -0.007476 | 1.000 |
| family_id | C1-ARS-F004 | C1-ARS-F003 | 0.00152 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F003 | 0.004785 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F003 | 0.004994 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F003 | 0.01382 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F003 | 0.01016 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F003 | 0.007768 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F003 | 0.008007 | 1.000 |
| family_id | C1-ARS-F005 | C1-ARS-F004 | 0.003265 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F004 | 0.003474 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F004 | 0.0123 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F004 | 0.008641 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F004 | 0.006247 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F004 | 0.006486 | 1.000 |
| family_id | C1-ARS-F006 | C1-ARS-F005 | 0.0002088 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F005 | 0.009038 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F005 | 0.005376 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F005 | 0.002982 | 1.000 |
| family_id | C1-ARS-F010 | C1-ARS-F005 | 0.003221 | 1.000 |
| family_id | C1-ARS-F007 | C1-ARS-F006 | 0.008829 | 1.000 |
| family_id | C1-ARS-F008 | C1-ARS-F006 | 0.005167 | 1.000 |
| family_id | C1-ARS-F009 | C1-ARS-F006 | 0.002774 | 1.000 |

_... and 52 more rows (see the CSV)._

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

