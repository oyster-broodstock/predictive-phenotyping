# Data report: C1-VIMS-rzpilot

2026-12-03 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 0266bf5

**C1-VIMS-rzpilot** (VIMS node) has 9 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271020), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.7087, p = 0.414; family_id F = 0.8607, p = 0.511.

## Experiment

| field | value |
|---|---|
| experiment_id | C1-VIMS-rzpilot |
| node | VIMS |
| cycle | C1 |
| title | Cycle 1 resazurin pilot (MOCK) |
| assays | measurements;resazurin_runs;resazurin_reads;resazurin_summary |
| start_date | 2027-10-20 |
| end_date | 2027-10-20 |
| status | complete |
| contact_operator_id | VIMS-OP04 |
| drive_folder | NA |
| notes | MOCK DATA |

Experiment README: [README.md](../../../../data/VIMS/C1-VIMS-rzpilot/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-VIMS-rzpilot_v2.csv, plate_metadata_C1-VIMS-rzpilot.csv, sizes_C1-VIMS-rzpilot.csv, temperature_C1-VIMS-rzpilot.csv | 5 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 20 | 1: 19, 3: 1 |
| resazurin_curve_features | processed | 40 | 3: 40 |
| resazurin_metabolism | processed | 100 | 3: 100 |
| resazurin_reads | processed | 120 | 1: 120 |
| resazurin_runs | processed | 1 | 3: 1 |
| resazurin_summary | processed | 20 | 3: 20 |

## Validation

All checks passed for this experiment.

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20271020-01 | 2027-10-20 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 20 | 4 | 0 | NA | Thermo Scientific (model to confirm; writes SkanIt exports) | NA | NA | NA | 3 |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| VIMS-RZ-20271020-01 | Incubator drifted to 21.4 C between 3 h and 4 h reads |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png](data_report_C1-VIMS-rzpilot_20261203_files/raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png)

## Incubation temperatures

From the temperature log: 20 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261203_files/temperature_by_run_C1-VIMS-rzpilot.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| VIMS-RZ-20271020-01 | 1 | 5 | 20 | 20 | 20.3 | 19.5 to 21.6 | 1.46 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/temperature_summary_C1-VIMS-rzpilot.csv).

## Quality control

162 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/qc_flagged_C1-VIMS-rzpilot.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_runs | 3 | Incubator drifted to 21.4 C between 3 h and 4 h reads; plates: 1 = P1; built from 5 exp... | 1 |
| measurements | 3 | MOCK DATA; length re-measured, possible transcription error | 1 |
| resazurin_curve_features | 3 | run flagged 3 | 38 |
| resazurin_summary | 3 | run flagged 3 | 19 |
| resazurin_curve_features | 3 | run flagged 3; size measurement VIMS-RZ-20271020-01-P1-C1 flagged 3 | 2 |
| resazurin_summary | 3 | run flagged 3; size measurement VIMS-RZ-20271020-01-P1-C1 flagged 3 | 1 |
| resazurin_metabolism | 3 | see resazurin_summary for this animal | 100 |

## Results

Each animal's AUC of `metabolism`. 20 animal(s) analysed; 0 left out because they are flagged 4 or 9 or have no AUC. Groups: `priming_treatment`, `treatment`, `family_id`.

![curves_mean_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261203_files/curves_mean_by_group_C1-VIMS-rzpilot.png)

![auc_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261203_files/auc_by_group_C1-VIMS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | 3 | 0.02602 | 0.004742 | 0.002738 | 0.02423 | 0.02243 | 0.0314 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | 1 | 0.02717 |  |  | 0.02717 | 0.02717 | 0.02717 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 3 | 0.02089 | 0.003727 | 0.002152 | 0.02017 | 0.01758 | 0.02493 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | 1 | 0.02435 |  |  | 0.02435 | 0.02435 | 0.02435 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | 2 | 0.02348 | 0.001936 | 0.001369 | 0.02348 | 0.02211 | 0.02484 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | 2 | 0.02822 | 0.006315 | 0.004465 | 0.02822 | 0.02375 | 0.03268 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | 3 | 0.01741 | 0.01223 | 0.007063 | 0.01474 | 0.006731 | 0.03076 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | 1 | 0.02058 |  |  | 0.02058 | 0.02058 | 0.02058 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | 3 | 0.02212 | 0.003692 | 0.002132 | 0.02115 | 0.019 | 0.0262 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | 1 | 0.02082 |  |  | 0.02082 | 0.02082 | 0.02082 |
| priming_treatment | CTRL | 10 | 0.02392 | 0.003777 | 0.001195 | 0.02429 | 0.01758 | 0.0314 |
| priming_treatment | THERM | 10 | 0.02164 | 0.007521 | 0.002378 | 0.02099 | 0.006731 | 0.03268 |
| treatment | CTRL | 10 | 0.02392 | 0.003777 | 0.001195 | 0.02429 | 0.01758 | 0.0314 |
| treatment | THERM | 10 | 0.02164 | 0.007521 | 0.002378 | 0.02099 | 0.006731 | 0.03268 |
| family_id | C1-VIMS-F001 | 5 | 0.0269 | 0.004761 | 0.002129 | 0.02423 | 0.02243 | 0.03268 |
| family_id | C1-VIMS-F002 | 4 | 0.01985 | 0.01112 | 0.005558 | 0.02096 | 0.006731 | 0.03076 |
| family_id | C1-VIMS-F003 | 4 | 0.02081 | 0.003047 | 0.001524 | 0.02037 | 0.01758 | 0.02493 |
| family_id | C1-VIMS-F004 | 4 | 0.02268 | 0.003214 | 0.001607 | 0.02275 | 0.019 | 0.0262 |
| family_id | C1-VIMS-F005 | 3 | 0.02259 | 0.002054 | 0.001186 | 0.02211 | 0.02082 | 0.02484 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.00002591 | 0.00002591 | 0.7087 | 0.414 |
|  | family_id | 4 | 0.0001258 | 0.00003146 | 0.8607 | 0.511 |
|  | Residuals | 14 | 0.0005117 | 0.00003655 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | THERM | CTRL | -0.002276 | 0.404 |
| treatment | THERM | CTRL | -0.002276 | 0.404 |
| family_id | C1-VIMS-F002 | C1-VIMS-F001 | -0.007049 | 0.971 |
| family_id | C1-VIMS-F003 | C1-VIMS-F001 | -0.006087 | 1.000 |
| family_id | C1-VIMS-F004 | C1-VIMS-F001 | -0.004224 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F001 | -0.004307 | 1.000 |
| family_id | C1-VIMS-F003 | C1-VIMS-F002 | 0.0009614 | 1.000 |
| family_id | C1-VIMS-F004 | C1-VIMS-F002 | 0.002825 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F002 | 0.002741 | 1.000 |
| family_id | C1-VIMS-F004 | C1-VIMS-F003 | 0.001864 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F003 | 0.00178 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F004 | -0.00008349 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | 0.001151 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.00513 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.001672 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.002543 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | 0.002201 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.008608 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.005439 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.003901 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.005195 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.00628 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.002823 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.003694 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | 0.00105 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.009759 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.00659 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.005051 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.006346 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.003458 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.002587 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.007331 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | -0.003478 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | -0.0003095 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.001229 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | -0.00006529 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | -0.0008711 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | 0.003873 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | -0.006936 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | -0.003767 | 1.000 |

_... and 17 more rows (see the CSV)._

## All outputs

Tables and figures for the current data are in [outputs/analysis/VIMS/C1-VIMS-rzpilot/](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/README.md).

- [qc_flagged_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/qc_flagged_C1-VIMS-rzpilot.csv)
- [runs_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/runs_C1-VIMS-rzpilot.csv)
- [analysis_data_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/analysis_data_C1-VIMS-rzpilot.csv)
- [auc_by_group_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/auc_by_group_C1-VIMS-rzpilot.csv)
- [curve_features_by_group_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/curve_features_by_group_C1-VIMS-rzpilot.csv)
- [trajectory_classes_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/trajectory_classes_C1-VIMS-rzpilot.csv)
- [anova_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/anova_C1-VIMS-rzpilot.csv)
- [pairwise_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/pairwise_C1-VIMS-rzpilot.csv)
- [temperature_readings_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/temperature_readings_C1-VIMS-rzpilot.csv)
- [temperature_summary_C1-VIMS-rzpilot.csv](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/tables/temperature_summary_C1-VIMS-rzpilot.csv)
- [raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png)
- [curves_individual_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/curves_individual_C1-VIMS-rzpilot.png)
- [curves_mean_by_group_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/curves_mean_by_group_C1-VIMS-rzpilot.png)
- [auc_by_group_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/auc_by_group_C1-VIMS-rzpilot.png)
- [auc_by_plate_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/auc_by_plate_C1-VIMS-rzpilot.png)
- [temperature_by_run_C1-VIMS-rzpilot.png](../../../../outputs/analysis/VIMS/C1-VIMS-rzpilot/figures/temperature_by_run_C1-VIMS-rzpilot.png)

## Data files used

- [data/VIMS/C1-VIMS-rzpilot/processed/measurements_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/measurements_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_curve_features_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_curve_features_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_metabolism_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_metabolism_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_reads_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_reads_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_runs_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_runs_C1-VIMS-rzpilot_20271020_v1.csv)
- [data/VIMS/C1-VIMS-rzpilot/processed/resazurin_summary_C1-VIMS-rzpilot_20271020_v1.csv](../../../../data/VIMS/C1-VIMS-rzpilot/processed/resazurin_summary_C1-VIMS-rzpilot_20271020_v1.csv)

