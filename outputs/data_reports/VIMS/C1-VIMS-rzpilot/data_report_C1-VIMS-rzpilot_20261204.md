# Data report: C1-VIMS-rzpilot

2026-12-04 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v2.0.0 · commit 2964e07

**C1-VIMS-rzpilot** (VIMS node) has 9 raw file(s), with 1 resazurin run(s) started on 1 date(s) (20271020), 1 plate(s) and 20 animal(s) analysed. Validation: **0 error(s)**, 0 warning(s) for this experiment. ANOVA on AUC (metabolism): priming_treatment F = 0.709, p = 0.414; family_id F = 0.8605, p = 0.511.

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

![raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png](data_report_C1-VIMS-rzpilot_20261204_files/raw_rfu_by_plate_C1-VIMS-rzpilot_20271020.png)

## Incubation temperatures

From the temperature log: 20 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261204_files/temperature_by_run_C1-VIMS-rzpilot.png)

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

![curves_mean_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261204_files/curves_mean_by_group_C1-VIMS-rzpilot.png)

![auc_by_group_C1-VIMS-rzpilot.png](data_report_C1-VIMS-rzpilot_20261204_files/auc_by_group_C1-VIMS-rzpilot.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | 3 | 0.026 | 0.004742 | 0.002738 | 0.02421 | 0.02241 | 0.03138 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | 1 | 0.02715 |  |  | 0.02715 | 0.02715 | 0.02715 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 3 | 0.02087 | 0.003727 | 0.002152 | 0.02015 | 0.01756 | 0.02491 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | 1 | 0.02433 |  |  | 0.02433 | 0.02433 | 0.02433 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | 2 | 0.02345 | 0.001936 | 0.001369 | 0.02345 | 0.02209 | 0.02482 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | 2 | 0.0282 | 0.006313 | 0.004464 | 0.0282 | 0.02374 | 0.03266 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | 3 | 0.01739 | 0.01224 | 0.007064 | 0.01472 | 0.006711 | 0.03074 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | 1 | 0.02056 |  |  | 0.02056 | 0.02056 | 0.02056 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | 3 | 0.0221 | 0.003693 | 0.002132 | 0.02113 | 0.01899 | 0.02618 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | 1 | 0.02081 |  |  | 0.02081 | 0.02081 | 0.02081 |
| priming_treatment | CTRL | 10 | 0.0239 | 0.003777 | 0.001194 | 0.02427 | 0.01756 | 0.03138 |
| priming_treatment | THERM | 10 | 0.02162 | 0.007522 | 0.002379 | 0.02097 | 0.006711 | 0.03266 |
| treatment | CTRL | 10 | 0.0239 | 0.003777 | 0.001194 | 0.02427 | 0.01756 | 0.03138 |
| treatment | THERM | 10 | 0.02162 | 0.007522 | 0.002379 | 0.02097 | 0.006711 | 0.03266 |
| family_id | C1-VIMS-F001 | 5 | 0.02688 | 0.00476 | 0.002129 | 0.02421 | 0.02241 | 0.03266 |
| family_id | C1-VIMS-F002 | 4 | 0.01983 | 0.01112 | 0.005559 | 0.02094 | 0.006711 | 0.03074 |
| family_id | C1-VIMS-F003 | 4 | 0.02079 | 0.003047 | 0.001523 | 0.02036 | 0.01756 | 0.02491 |
| family_id | C1-VIMS-F004 | 4 | 0.02266 | 0.003215 | 0.001608 | 0.02273 | 0.01899 | 0.02618 |
| family_id | C1-VIMS-F005 | 3 | 0.02257 | 0.002053 | 0.001185 | 0.02209 | 0.02081 | 0.02482 |

### ANOVA

Model: `y ~ priming_treatment + treatment + family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | priming_treatment | 1 | 0.00002592 | 0.00002592 | 0.709 | 0.414 |
|  | family_id | 4 | 0.0001258 | 0.00003146 | 0.8605 | 0.511 |
|  | Residuals | 14 | 0.0005118 | 0.00003656 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| priming_treatment | THERM | CTRL | -0.002277 | 0.404 |
| treatment | THERM | CTRL | -0.002277 | 0.404 |
| family_id | C1-VIMS-F002 | C1-VIMS-F001 | -0.007049 | 0.971 |
| family_id | C1-VIMS-F003 | C1-VIMS-F001 | -0.006086 | 1.000 |
| family_id | C1-VIMS-F004 | C1-VIMS-F001 | -0.004223 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F001 | -0.004309 | 1.000 |
| family_id | C1-VIMS-F003 | C1-VIMS-F002 | 0.0009629 | 1.000 |
| family_id | C1-VIMS-F004 | C1-VIMS-F002 | 0.002826 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F002 | 0.00274 | 1.000 |
| family_id | C1-VIMS-F004 | C1-VIMS-F003 | 0.001863 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F003 | 0.001777 | 1.000 |
| family_id | C1-VIMS-F005 | C1-VIMS-F004 | -0.00008603 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | 0.00115 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.005129 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.00167 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.002546 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | 0.002199 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.008609 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.005439 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.003901 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F001 | -0.005196 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.006279 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.00282 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.003696 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | 0.001049 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.009759 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.006588 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.005051 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F002 | -0.006346 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.003459 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.002583 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.007328 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | -0.00348 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | -0.0003096 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F004 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | 0.001228 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F003 | -0.00006677 | 1.000 |
| group | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F005 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | -0.0008759 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F001 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | 0.003869 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F002 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | -0.006939 | 1.000 |
| group | priming_treatment THERM · treatment THERM · family_id C1-VIMS-F003 | priming_treatment CTRL · treatment CTRL · family_id C1-VIMS-F004 | -0.003769 | 1.000 |

_... and 17 more rows (see the CSV)._

### Resazurin SOP checks

- **Group size (SOP 9.1, n = 20 per group where possible):** 2 of 2 group(s) have fewer than 20 animals: priming_treatment CTRL · treatment CTRL (10); priming_treatment THERM · treatment THERM (10).
- **Linear phase (SOP 13.6):** no plate levelled off before its final read.
- **Survival (SOP 10):** no survival checks uploaded (Survival tab of the datasheet).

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

