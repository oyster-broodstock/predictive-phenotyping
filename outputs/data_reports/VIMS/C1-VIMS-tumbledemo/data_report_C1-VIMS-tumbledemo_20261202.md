# Data report: C1-VIMS-tumbledemo

2026-12-02 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0a89534

**C1-VIMS-tumbledemo** (VIMS node) has 2 raw file(s), with 2 resazurin run(s) started on 1 date(s) (20261112), 12 plate(s) and 99 animal(s) analysed. Validation: **13 error(s)**, 2 warning(s) for this experiment. ANOVA on AUC (corrected_fc): temp_c (between plates) F = 2.277, p = 0.166.

> **Note:** No shell sizes, so results use the blank-corrected fold change (`corrected_fc`), not size-normalized metabolism.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-VIMS-tumbledemo |
| node | VIMS |
| cycle | C1 |
| title | USDA team demo: tumbled vs not tumbled oysters at 36 and ~24 C (12-well plates) |
| assays | resazurin_runs;resazurin_reads |
| start_date | 11/12/26 |
| end_date | 11/12/26 |
| status | complete |
| contact_operator_id | VIMS-OP01 |
| drive_folder | NA |
| notes | DEMO from VIMS 2026-11-12 (USDA-CAP-MetaData.xlsx); no shell sizes |

Experiment README: [README.md](../../../../data/VIMS/C1-VIMS-tumbledemo/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-VIMS-tumbledemo.csv, temperature_C1-VIMS-tumbledemo.csv | 0 |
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
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate metadata sheet but no plate-reader files in raw/ |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate1' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate1_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate2' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate2_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate3' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate3_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate4' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate4_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate5' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate5_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate6' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate6_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate7' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate7_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate8' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate8_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate9' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate9_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate10' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate10_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate11' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate11_T0.txt) |
| ERROR | data/VIMS/C1-VIMS-tumbledemo/raw/plate_metadata_C1-VIMS-tumbledemo.csv |  |  | Plate 'plate12' on 20261112 is in the metadata sheet but has no plate-reader files (expected names like 20261112_plate12_T0.txt) |
| WARNING | data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_runs_C1-VIMS-tumbledemo_20261112_v1.csv | 2,3 | run_date | run_date is outside the experiment's start/end dates in metadata/experiments.csv |
| WARNING | data/VIMS/C1-VIMS-tumbledemo/raw |  |  | No size sheet (sizes_C1-VIMS-tumbledemo.csv): results will not be normalized by shell size |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20261112-01 | 2026-11-12 | 36 | 12_well | 6 | 0, 1, 2, 3 | 54 | 18 | 0 | VIMS-OP01 | VIMS-PR02 | 9 |
| VIMS-RZ-20261112-02 | 2026-11-12 | 24 | 12_well | 6 | 0, 1, 2, 3 | 54 | 18 | 0 | VIMS-OP01 | VIMS-PR02 | 9 |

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

![raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png](data_report_C1-VIMS-tumbledemo_20261202_files/raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png)

## Incubation temperatures

From the temperature log: 196 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261202_files/temperature_by_run_C1-VIMS-tumbledemo.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| 20261112 (no run) | 12 | 4 | 196 | 24, 36 | 30.03 | 23.1 to 36.7 | -0.65 | ok |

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

Each animal's AUC of `corrected_fc`. 99 animal(s) analysed; 9 left out because they are flagged 4 or 9 or have no AUC. Groups: `temp_c`.

![curves_mean_by_group_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261202_files/curves_mean_by_group_C1-VIMS-tumbledemo.png)

![auc_by_group_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261202_files/auc_by_group_C1-VIMS-tumbledemo.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 24 | 54 | 21.04 | 18.2 | 2.477 | 16.36 | 1.475 | 97.64 |
| group | temp_c 36 | 45 | 31.27 | 15.14 | 2.257 | 27.23 | 5.032 | 83.93 |

### ANOVA

Model: `y ~ temp_c + Error(plate_id)`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
| between plates | temp_c | 1 | 2572 | 2572 | 2.277 | 0.166 |
| between plates | Residuals | 9 | 10160 | 1129 |  |  |
| within plates | Residuals | 88 | 17490 | 198.7 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| temp_c | 36 | 24 | 10.24 | 0.003 |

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

