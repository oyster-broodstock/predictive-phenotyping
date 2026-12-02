# Data report: C1-VIMS-tumbledemo

2026-12-01 · made by `code/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0

**C1-VIMS-tumbledemo** (VIMS node) has 1 dated raw folder(s) (20261112) with 2 resazurin run(s), 12 plate(s) and 99 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (corrected_fc): temp_c (between plates) F = 1.898, p = 0.211; tumbled (between plates) F = 0.2399, p = 0.639; temp_c:tumbled (between plates) F = 0.261, p = 0.625; tumbled (within plates) F = 7.023, p = 0.010; temp_c:tumbled (within plates) F = 0.07288, p = 0.788.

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

| folder | tables | exports_and_other_files |
|---|---|---|
| raw/20261112/ | resazurin_reads, resazurin_runs | 51 |
| processed/ | resazurin_curve_features, resazurin_metabolism, resazurin_summary | 0 |

| table | stage | folders | rows | qc_flags |
|---|---|---|---|---|
| resazurin_curve_features | processed | processed | 99 | 1: 99 |
| resazurin_metabolism | processed | processed | 423 | 9: 423 |
| resazurin_summary | processed | processed | 108 | 9: 108 |
| resazurin_reads | raw | 20261112 | 564 | 1: 564 |
| resazurin_runs | raw | 20261112 | 2 | 9: 2 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | folder | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | instrument | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20261112-01 | raw/20261112/ | 2026-11-12 | 36 | 12_well | 6 | 0, 1, 2, 3 | 54 | 18 | 0 | VIMS-OP01 | VIMS-PR02 | 9 |
| VIMS-RZ-20261112-02 | raw/20261112/ | 2026-11-12 | 24 | 12_well | 6 | 0, 1, 2, 3 | 54 | 18 | 0 | VIMS-OP01 | VIMS-PR02 | 9 |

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

![raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png](data_report_C1-VIMS-tumbledemo_20261201_files/raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png)

## Quality control

533 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-VIMS-tumbledemo.csv](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/tables/qc_flagged_C1-VIMS-tumbledemo.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_metabolism | 9 | no T0 read for this animal | 27 |
| resazurin_summary | 9 | no shell_length_mm for this animal | 99 |
| resazurin_summary | 9 | no shell_length_mm for this animal; no T0 read | 9 |
| resazurin_runs | 9 | plates: demoplate1 = P1; demoplate2 = P2; demoplate5 = P3; demoplate6 = P4; demoplate9 ... | 1 |
| resazurin_runs | 9 | plates: demoplate3 = P1; demoplate4 = P2; demoplate7 = P3; demoplate8 = P4; demoplate11... | 1 |
| resazurin_metabolism | 9 | see resazurin_summary for this animal | 396 |

## Results

Each animal's AUC of `corrected_fc`. 99 animal(s) analysed; 9 left out because they are flagged 4 or 9 or have no AUC. Groups from [design_C1-VIMS-tumbledemo.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/design_C1-VIMS-tumbledemo.csv).

![curves_mean_by_group_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261201_files/curves_mean_by_group_C1-VIMS-tumbledemo.png)

![auc_by_group_C1-VIMS-tumbledemo.png](data_report_C1-VIMS-tumbledemo_20261201_files/auc_by_group_C1-VIMS-tumbledemo.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 24 · tumbled no | 27 | 24.84 | 22.2 | 4.273 | 18.7 | 1.695 | 97.64 |
| group | temp_c 24 · tumbled yes | 27 | 17.23 | 12.35 | 2.376 | 13.83 | 1.475 | 64.85 |
| group | temp_c 36 · tumbled no | 21 | 35.91 | 20.38 | 4.448 | 29.35 | 5.032 | 83.93 |
| group | temp_c 36 · tumbled yes | 24 | 27.22 | 6.368 | 1.3 | 25.71 | 15.91 | 38.86 |
| temp_c | 24 | 54 | 21.04 | 18.2 | 2.477 | 16.36 | 1.475 | 97.64 |
| temp_c | 36 | 45 | 31.27 | 15.14 | 2.257 | 27.23 | 5.032 | 83.93 |
| tumbled | no | 48 | 29.68 | 21.92 | 3.163 | 23.21 | 1.695 | 97.64 |
| tumbled | yes | 51 | 21.93 | 11.1 | 1.555 | 21.87 | 1.475 | 64.85 |

### ANOVA

Model: `y ~ temp_c * tumbled + Error(plate_id)`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
| between plates | temp_c | 1 | 2572 | 2572 | 1.898 | 0.211 |
| between plates | tumbled | 1 | 325.1 | 325.1 | 0.2399 | 0.639 |
| between plates | temp_c:tumbled | 1 | 353.7 | 353.7 | 0.261 | 0.625 |
| between plates | Residuals | 7 | 9486 | 1355 |  |  |
| within plates | tumbled | 1 | 1319 | 1319 | 7.023 | 0.010 |
| within plates | temp_c:tumbled | 1 | 13.69 | 13.69 | 0.07288 | 0.788 |
| within plates | Residuals | 86 | 16150 | 187.8 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| temp_c | 36 | 24 | 10.24 | 0.003 |
| tumbled | yes | no | -7.749 | 0.027 |
| group | temp_c 24 · tumbled yes | temp_c 24 · tumbled no | -7.605 | 0.246 |
| group | temp_c 36 · tumbled no | temp_c 24 · tumbled no | 11.07 | 0.119 |
| group | temp_c 36 · tumbled yes | temp_c 24 · tumbled no | 2.379 | 0.610 |
| group | temp_c 36 · tumbled no | temp_c 24 · tumbled yes | 18.67 | 0.001 |
| group | temp_c 36 · tumbled yes | temp_c 24 · tumbled yes | 9.984 | 0.136 |
| group | temp_c 36 · tumbled yes | temp_c 36 · tumbled no | -8.689 | 0.246 |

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
- [raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/raw/20261112/raw_rfu_by_plate_C1-VIMS-tumbledemo_20261112.png)
- [curves_individual_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/curves_individual_C1-VIMS-tumbledemo.png)
- [curves_mean_by_group_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/curves_mean_by_group_C1-VIMS-tumbledemo.png)
- [auc_by_group_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/auc_by_group_C1-VIMS-tumbledemo.png)
- [auc_by_plate_C1-VIMS-tumbledemo.png](../../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/figures/auc_by_plate_C1-VIMS-tumbledemo.png)

## Data files used

- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_curve_features_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_curve_features_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_metabolism_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_metabolism_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_summary_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/processed/resazurin_summary_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/raw/20261112/resazurin_reads_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/raw/20261112/resazurin_reads_C1-VIMS-tumbledemo_20261112_v1.csv)
- [data/VIMS/C1-VIMS-tumbledemo/raw/20261112/resazurin_runs_C1-VIMS-tumbledemo_20261112_v1.csv](../../../../data/VIMS/C1-VIMS-tumbledemo/raw/20261112/resazurin_runs_C1-VIMS-tumbledemo_20261112_v1.csv)

