# Data report: C1-UW-training

2026-12-24 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 91f3c73 + uncommitted changes

**C1-UW-training** (UW node) has 4 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20261223), 1 plate(s) and 11 animal(s) analysed. Validation: **0 error(s)**, 4 warning(s) for this experiment.

> **Note:** 3 plate/timepoint(s) averaged more than 2 °C from their target incubation temperature (see Incubation temperatures).

## Experiment

| field | value |
|---|---|
| experiment_id | C1-UW-training |
| node | UW |
| cycle | C1 |
| title | Training reassuring assays |
| assays | resazurin_runs;resazurin_reads;measurements |
| start_date | 2026-12-23 |
| end_date | 2026-12-23 |
| status | complete |
| contact_operator_id | SJW |
| drive_folder | NA |
| notes | Intro for Kate |

Experiment README: [README.md](../../../../data/UW/C1-UW-training/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | datasheet_C1-UW-training.xlsx | 3 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 11 | 1: 11 |
| resazurin_curve_features | processed | 22 | 1: 22 |
| resazurin_metabolism | processed | 33 | 1: 33 |
| resazurin_reads | processed | 36 | 1: 36 |
| resazurin_runs | processed | 1 | 9: 1 |
| resazurin_summary | processed | 11 | 1: 11 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/UW/C1-UW-training/processed/resazurin_runs_C1-UW-training_20261223_v1.csv | 2 | excitation_nm | Differs from the expected value 530 in the SOP |
| WARNING | data/UW/C1-UW-training/raw/datasheet_C1-UW-training.xlsx::Runs |  |  | Randomization is required by the SOP (9.1) but is marked N for: randomized_families, randomized_loading, randomized_positions. Explain it in sop_deviations |
| WARNING | data/UW/C1-UW-training/raw/datasheet_C1-UW-training.xlsx::Temperatures |  |  | 3 plate/timepoint(s) averaged more than 2 °C from their target temperature: 20261223 1 T0 17.4 °C (target 36); 20261223 1 T0.5 30.0 °C (target 36); 20261223 1 T1 32.7 °C (target 36) |
| WARNING | data/UW/C1-UW-training/raw/datasheet_C1-UW-training.xlsx::Wells |  |  | 1 plate(s) have fewer than 3 blank wells (the SOP asks for 3 to 8 per plate, spread across it): 20261223 1 |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261223-01 | 2026-12-23 | 36 | 12_well | 1 | 0, 0.5, 1 | 11 | 1 | 0 | 1 | Agilent BioTek Synergy HTX | Farm specific | Puget Sound | General excess | 9 |

Required run fields still `NA` (the validator allows these only when the run is flagged 4 or 9):

| run_id | missing |
|---|---|
| UW-RZ-20261223-01 | antibiotic |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20261223-01 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-training_20261223.png](data_report_C1-UW-training_20261224_files/raw_rfu_by_plate_C1-UW-training_20261223.png)

## Incubation temperatures

From the temperature log: 3 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-training.png](data_report_C1-UW-training_20261224_files/temperature_by_run_C1-UW-training.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261223-01 | 1 | 3 | 3 | 36 | 26.7 | 17.4 to 32.7 | -18.6 | check |

Plate/timepoints to check:

| run | date | plate | timepoint_h | n | mean | sd | min | max | target_c | deviation_c | check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261223-01 | 20261223 | P01 | 0 | 1 | 17.4 |  | 17.4 | 17.4 | 36 | -18.6 | off by > 2 °C |
| UW-RZ-20261223-01 | 20261223 | P01 | 0.5 | 1 | 30 |  | 30 | 30 | 36 | -6 | off by > 2 °C |
| UW-RZ-20261223-01 | 20261223 | P01 | 1 | 1 | 32.7 |  | 32.7 | 32.7 | 36 | -3.3 | off by > 2 °C |

Every plate and timepoint: [temperature_summary_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/temperature_summary_C1-UW-training.csv).

## Quality control

1 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/qc_flagged_C1-UW-training.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_runs | 9 | plates: 1 = P1; built from 3 export(s) started 20261223 (gen5_results); not in the plat... | 1 |

## Results

Each animal's AUC of `metabolism`. 11 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC.

![curves_mean_by_group_C1-UW-training.png](data_report_C1-UW-training_20261224_files/curves_mean_by_group_C1-UW-training.png)

![auc_by_group_C1-UW-training.png](data_report_C1-UW-training_20261224_files/auc_by_group_C1-UW-training.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | all animals | 11 | 0.008929 | 0.002528 | 0.0007624 | 0.008308 | 0.005858 | 0.01353 |

_No ANOVA: the data have no group factor with two or more levels (add a treatment column to the plate metadata sheet to define groups)._

### Resazurin SOP checks

- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** 0 of 11 checked animal(s) died during the assay.

| status | n | mean_auc | sd |
|---|---|---|---|
| survived | 11 | 0.008929 | 0.002528 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-training/](../../../../outputs/analysis/UW/C1-UW-training/README.md).

- [qc_flagged_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/qc_flagged_C1-UW-training.csv)
- [runs_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/runs_C1-UW-training.csv)
- [analysis_data_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/analysis_data_C1-UW-training.csv)
- [auc_by_group_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/auc_by_group_C1-UW-training.csv)
- [curve_features_by_group_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/curve_features_by_group_C1-UW-training.csv)
- [trajectory_classes_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/trajectory_classes_C1-UW-training.csv)
- [auc_by_survival_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/auc_by_survival_C1-UW-training.csv)
- [temperature_readings_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/temperature_readings_C1-UW-training.csv)
- [temperature_summary_C1-UW-training.csv](../../../../outputs/analysis/UW/C1-UW-training/tables/temperature_summary_C1-UW-training.csv)
- [raw_rfu_by_plate_C1-UW-training_20261223.png](../../../../outputs/analysis/UW/C1-UW-training/figures/raw_rfu_by_plate_C1-UW-training_20261223.png)
- [curves_individual_C1-UW-training.png](../../../../outputs/analysis/UW/C1-UW-training/figures/curves_individual_C1-UW-training.png)
- [curves_mean_by_group_C1-UW-training.png](../../../../outputs/analysis/UW/C1-UW-training/figures/curves_mean_by_group_C1-UW-training.png)
- [auc_by_group_C1-UW-training.png](../../../../outputs/analysis/UW/C1-UW-training/figures/auc_by_group_C1-UW-training.png)
- [auc_by_plate_C1-UW-training.png](../../../../outputs/analysis/UW/C1-UW-training/figures/auc_by_plate_C1-UW-training.png)
- [temperature_by_run_C1-UW-training.png](../../../../outputs/analysis/UW/C1-UW-training/figures/temperature_by_run_C1-UW-training.png)

## Data files used

- [data/UW/C1-UW-training/processed/measurements_C1-UW-training_20261223_v1.csv](../../../../data/UW/C1-UW-training/processed/measurements_C1-UW-training_20261223_v1.csv)
- [data/UW/C1-UW-training/processed/resazurin_curve_features_C1-UW-training_20261223_v1.csv](../../../../data/UW/C1-UW-training/processed/resazurin_curve_features_C1-UW-training_20261223_v1.csv)
- [data/UW/C1-UW-training/processed/resazurin_metabolism_C1-UW-training_20261223_v1.csv](../../../../data/UW/C1-UW-training/processed/resazurin_metabolism_C1-UW-training_20261223_v1.csv)
- [data/UW/C1-UW-training/processed/resazurin_reads_C1-UW-training_20261223_v1.csv](../../../../data/UW/C1-UW-training/processed/resazurin_reads_C1-UW-training_20261223_v1.csv)
- [data/UW/C1-UW-training/processed/resazurin_runs_C1-UW-training_20261223_v1.csv](../../../../data/UW/C1-UW-training/processed/resazurin_runs_C1-UW-training_20261223_v1.csv)
- [data/UW/C1-UW-training/processed/resazurin_summary_C1-UW-training_20261223_v1.csv](../../../../data/UW/C1-UW-training/processed/resazurin_summary_C1-UW-training_20261223_v1.csv)

