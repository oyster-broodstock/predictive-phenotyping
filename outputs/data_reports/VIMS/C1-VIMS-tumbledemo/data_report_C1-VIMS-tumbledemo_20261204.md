# Data report: C1-VIMS-tumbledemo

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 39d8700 + uncommitted changes

**C1-VIMS-tumbledemo** (VIMS node) has 50 raw file(s), with 2 resazurin run(s) started on 1 date(s) (20261112), 12 plate(s) and 99 animal(s) analysed. Validation: **0 error(s)**, 2 warning(s) for this experiment. ANOVA on AUC (corrected_fc): temp_c (between plates) F = 1.87, p = 0.214; tumbled (between plates) F = 0.4719, p = 0.514; temp_c:tumbled (between plates) F = 0.2442, p = 0.636; tumbled (within plates) F = 7.023, p = 0.010; temp_c:tumbled (within plates) F = 0.07288, p = 0.788.

> **Note:** No shell sizes, so results use the blank-corrected fold change (`corrected_fc`), not size-normalized metabolism.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-VIMS-tumbledemo |
| node | VIMS |
| cycle | C1 |
| title | USDA team demo: tumbled vs not tumbled oysters at 36 and ~24 C (12-well plates) |
| assays | resazurin_runs;resazurin_reads |
| start_date | 2026-11-12 |
| end_date | 2026-11-12 |
| status | complete |
| contact_operator_id | VIMS-OP01 |
| drive_folder | NA |
| notes | DEMO from VIMS 2026-11-12 (USDA-CAP-MetaData.xlsx); no shell sizes |

Experiment README: [README.md](../../../../data/VIMS/C1-VIMS-tumbledemo/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-VIMS-tumbledemo.csv, temperature_C1-VIMS-tumbledemo.csv | 48 |
| processed/ | resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| resazurin_curve_features | processed | 99 | 1: 99 |
| resazurin_metabolism | processed | 423 | 9: 423 |
| resazurin_reads | processed | 564 | 1: 564 |
| resazurin_runs | processed | 2 | 9: 2 |
| resazurin_summary | processed | 108 | 9: 108 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| WARNING | data/VIMS/C1-VIMS-tumbledemo/raw |  |  | No size sheet (sizes_C1-VIMS-tumbledemo.csv): results will not be normalized by shell size |
| WARNING | data/VIMS/C1-VIMS-tumbledemo/raw/20261112_plate9_T1.xlsx |  |  | 1 plate(s) have no T0 file, so their first read is used as the baseline (20261112 plate 9: T1). If the first read really was at 0 h, rename it T0 |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20261112-01 | 2026-11-12 | 36 | 12_well | 6 | 0, 1, 2, 3 | 54 | 18 | 0 | VIMS-OP01 | VIMS-PR02 | NA | NA | NA | 9 |
| VIMS-RZ-20261112-02 | 2026-11-12 | 24 | 12_well | 6 | 0, 1, 2, 3 | 54 | 18 | 0 | VIMS-OP01 | VIMS-PR02 | NA | NA | NA | 9 |

Required run fields still `NA` (the validator allows these only when the run is flagged 4 or 9):

| run_id | missing |
|---|---|
| VIMS-RZ-20261112-01 | reagent_lot, antibiotic, volume_ul, gain |
| VIMS-RZ-20261112-02 | reagent_lot, antibiotic, volume_ul, gain |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| VIMS-RZ-20261112-01 | demo run: 12-well plates, column 1 blanks only, 3 timepoints after T0 |
| VIMS-RZ-20261112-02 | demo run: 12-well plates, column 1 blanks only, 3 timepoints after T0 |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png](data_report_C1-VIMS-tumbledemo_20261204_files/raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png)

## Incubation temperatures

From the temperature log: 196 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261204_files/temperature_by_run_C1-VIMS-tumbledemo.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20261112-01 | 6 | 4 | 100 | 36 | 35.93 | 35.1 to 36.7 | -0.65 | ok |
| VIMS-RZ-20261112-02 | 6 | 4 | 96 | 24 | 23.89 | 23.1 to 24.5 | -0.55 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/temperature_summary_C1-VIMS-tumbledemo.csv).

## Quality control

533 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/qc_flagged_C1-VIMS-tumbledemo.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_summary | 9 | no shell_length_mm for this animal | 99 |
| resazurin_summary | 9 | no shell_length_mm for this animal; no T0 read | 9 |
| resazurin_metabolism | 9 | no T0 read for this animal | 27 |
| resazurin_runs | 9 | plates: 1 = P1; 2 = P2; 5 = P3; 6 = P4; 9 = P5; 10 = P6; built from 23 export(s) starte... | 1 |
| resazurin_runs | 9 | plates: 3 = P1; 4 = P2; 7 = P3; 8 = P4; 11 = P5; 12 = P6; built from 24 export(s) start... | 1 |
| resazurin_metabolism | 9 | see resazurin_summary for this animal | 396 |

## Results

Each animal's AUC of `corrected_fc`. 99 animal(s) analysed; 9 left out because they are flagged 4 or 9 or have no AUC. Groups: `temp_c`, `tumbled`.

![curves_mean_by_group_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261204_files/curves_mean_by_group_C1-VIMS-tumbledemo.png)

![auc_by_group_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261204_files/auc_by_group_C1-VIMS-tumbledemo.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 24 · tumbled no | 27 | 25.03 | 22.22 | 4.276 | 19.17 | 3.01 | 98.29 |
| group | temp_c 24 · tumbled yes | 27 | 16.88 | 12.74 | 2.451 | 12.48 | 2.79 | 65.25 |
| group | temp_c 36 · tumbled no | 21 | 36.17 | 20.59 | 4.494 | 29.69 | 3.666 | 84.24 |
| group | temp_c 36 · tumbled yes | 24 | 27.01 | 6.312 | 1.288 | 25.17 | 17.41 | 38.24 |
| temp_c | 24 | 54 | 20.96 | 18.4 | 2.504 | 15.19 | 2.79 | 98.29 |
| temp_c | 36 | 45 | 31.28 | 15.33 | 2.285 | 27.45 | 3.666 | 84.24 |
| tumbled | no | 48 | 29.9 | 22.02 | 3.178 | 23.02 | 3.01 | 98.29 |
| tumbled | yes | 51 | 21.65 | 11.35 | 1.589 | 22.04 | 2.79 | 65.25 |

### ANOVA

Model: `y ~ temp_c * tumbled + Error(plate_id)`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
| between plates | temp_c | 1 | 2618 | 2618 | 1.87 | 0.214 |
| between plates | tumbled | 1 | 660.8 | 660.8 | 0.4719 | 0.514 |
| between plates | temp_c:tumbled | 1 | 342 | 342 | 0.2442 | 0.636 |
| between plates | Residuals | 7 | 9803 | 1400 |  |  |
| within plates | tumbled | 1 | 1319 | 1319 | 7.023 | 0.010 |
| within plates | temp_c:tumbled | 1 | 13.69 | 13.69 | 0.07288 | 0.788 |
| within plates | Residuals | 86 | 16150 | 187.8 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| temp_c | 36 | 24 | 10.33 | 0.003 |
| tumbled | yes | no | -8.256 | 0.020 |
| group | temp_c 24 · tumbled yes | temp_c 24 · tumbled no | -8.143 | 0.207 |
| group | temp_c 36 · tumbled no | temp_c 24 · tumbled no | 11.15 | 0.120 |
| group | temp_c 36 · tumbled yes | temp_c 24 · tumbled no | 1.979 | 0.673 |
| group | temp_c 36 · tumbled no | temp_c 24 · tumbled yes | 19.29 | <0.001 |
| group | temp_c 36 · tumbled yes | temp_c 24 · tumbled yes | 10.12 | 0.133 |
| group | temp_c 36 · tumbled yes | temp_c 36 · tumbled no | -9.167 | 0.207 |

### Resazurin SOP checks

- **Group size (SOP 9.1):** all 4 group(s) have at least 20 animals.
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

## All outputs

Tables and figures for the current data are in [outputs/analysis/VIMS/C1-VIMS-tumbledemo/](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/README.md).

- [qc_flagged_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/qc_flagged_C1-VIMS-tumbledemo.csv)
- [runs_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/runs_C1-VIMS-tumbledemo.csv)
- [analysis_data_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/analysis_data_C1-VIMS-tumbledemo.csv)
- [auc_by_group_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/auc_by_group_C1-VIMS-tumbledemo.csv)
- [curve_features_by_group_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/curve_features_by_group_C1-VIMS-tumbledemo.csv)
- [trajectory_classes_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/trajectory_classes_C1-VIMS-tumbledemo.csv)
- [anova_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/anova_C1-VIMS-tumbledemo.csv)
- [pairwise_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/pairwise_C1-VIMS-tumbledemo.csv)
- [temperature_readings_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/temperature_readings_C1-VIMS-tumbledemo.csv)
- [temperature_summary_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/temperature_summary_C1-VIMS-tumbledemo.csv)
- [raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png)
- [curves_individual_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/curves_individual_C1-VIMS-tumbledemo.png)
- [curves_mean_by_group_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/curves_mean_by_group_C1-VIMS-tumbledemo.png)
- [auc_by_group_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/auc_by_group_C1-VIMS-tumbledemo.png)
- [auc_by_plate_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/auc_by_plate_C1-VIMS-tumbledemo.png)
- [temperature_by_run_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/temperature_by_run_C1-VIMS-tumbledemo.png)

## Data files used

- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_curve_features_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_curve_features_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_metabolism_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_metabolism_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_reads_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_reads_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_runs_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_runs_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_summary_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_summary_C1-VIMS-tumbledemo_20261112_v1.csv)

