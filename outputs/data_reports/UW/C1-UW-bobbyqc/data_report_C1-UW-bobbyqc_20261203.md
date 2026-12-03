# Data report: C1-UW-bobbyqc

2026-12-03 · made by `pipeline/experiment_report.Rmd` · dictionary v0.1+amendments · rz-pipeline v1.0.0 · commit 8ca6f0d + uncommitted changes

**C1-UW-bobbyqc** (UW node) has 13 raw file(s), with 2 resazurin run(s) started on 1 date(s) (20261202), 3 plate(s) and 14 animal(s) analysed. Validation: **12 error(s)**, 7 warning(s) for this experiment. ANOVA on AUC (corrected_fc): treatment F = 0.9715, p = 0.362; family_id F = 3.672, p = 0.082; treatment:family_id F = 0.9874, p = 0.459.

> **Note:** Only 13 of 14 animals have a shell size, so results use the blank-corrected fold change (`corrected_fc`) for everyone. Set `metric = "metabolism"` to analyse only the measured animals.

## Experiment

_None._

Experiment README: [README.md](../../../../data/UW/C1-UW-bobbyqc/README.md)

## Data in the repo

| folder | tables | upload_sheets | plate_reader_files |
|---|---|---|---|
| raw/ |  | plate_metadata_C1-UW-bobbyqc.csv, sizes_C1-UW-bobbyqc.csv, temperature_C1-UW-bobbyqc.csv | 10 |
| processed/ | measurements, resazurin_curve_features, resazurin_metabolism, resazurin_reads, resazurin_runs, resazurin_summary |  | 0 |

| table | stage | rows | qc_flags |
|---|---|---|---|
| measurements | processed | 39 | 1: 39 |
| resazurin_curve_features | processed | 61 | 1: 27, 4: 34 |
| resazurin_metabolism | processed | 160 | 1: 65, 4: 60, 9: 35 |
| resazurin_reads | processed | 192 | 1: 192 |
| resazurin_runs | processed | 2 | 9: 2 |
| resazurin_summary | processed | 40 | 1: 13, 4: 20, 9: 7 |

## Validation

| level | file | row | field | message |
|---|---|---|---|---|
| ERROR | data/UW/C1-UW-bobbyqc |  |  | Experiment folder needs a file named exactly README.md: rename experiment_README.md to README.md |
| ERROR | data/UW/C1-UW-bobbyqc |  |  | Experiment is not registered in metadata/experiments.csv |
| ERROR | data/UW/C1-UW-bobbyqc/experiment_README.md |  |  | Name the experiment README exactly README.md |
| ERROR | data/UW/C1-UW-bobbyqc/processed/measurements_C1-UW-bobbyqc_20261202_v1.csv | 21,22,23,24,25,26 | shell_length_mm | Not a number (use . as decimal separator, no units in cells) |
| ERROR | data/UW/C1-UW-bobbyqc/processed/resazurin_runs_C1-UW-bobbyqc_20261202_v1.csv | 2,3 | experiment_id | Value not found in experiments.experiment_id - add it to metadata/experiments.csv first |
| ERROR | data/UW/C1-UW-bobbyqc/raw/20261202_plate2_4hr.txt |  |  | Plate-reader file without a timepoint in its name. Name exports <YYYYMMDD>_<plate>_T<hours>, e.g. 20271021_plate1_T0.txt (or move a stray sheet to Drive) |
| ERROR | data/UW/C1-UW-bobbyqc/raw/plate_metadata_C1-UW-bobbyqc.csv |  |  | temperature_c must be the same for every well of a plate (plates: 20261202 1) |
| ERROR | data/UW/C1-UW-bobbyqc/raw/plate2_T3.txt |  |  | Plate-reader file name must start with the date the plate was started (its T0), as YYYYMMDD, e.g. 20271021_plate1_T0.txt |
| ERROR | data/UW/C1-UW-bobbyqc/raw/sizes_C1-UW-bobbyqc.csv | 13 |  | No sample well with this date, plate and well in the plate metadata sheet |
| ERROR | data/UW/C1-UW-bobbyqc/raw/sizes_C1-UW-bobbyqc.csv | 22,23,24,25,26,27 |  | shell_length_mm must be a positive number, with no units in the cell |
| ERROR | data/UW/C1-UW-bobbyqc/raw/temperature_C1-UW-bobbyqc.csv | 6,7,8,9,10,11,12,13 |  | temperature_c must be a number in °C (between -5 and 60), with no units in the cell |
| ERROR | data/UW/C1-UW-bobbyqc/raw/temperature_C1-UW-bobbyqc.csv | 22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41 |  | No plate with this date and plate label in the plate metadata sheet |
| WARNING | data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv |  |  | Plate UW-RZ-20261202-02-P1 has no blank wells at timepoint 0 (the SOP requires blanks on every plate) |
| WARNING | data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv |  |  | Plate UW-RZ-20261202-02-P1 has no blank wells at timepoint 1 (the SOP requires blanks on every plate) |
| WARNING | data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv |  |  | Plate UW-RZ-20261202-02-P1 has no blank wells at timepoint 2 (the SOP requires blanks on every plate) |
| WARNING | data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv |  |  | Plate UW-RZ-20261202-02-P1 has no blank wells at timepoint 3 (the SOP requires blanks on every plate) |
| WARNING | data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv |  |  | Plate UW-RZ-20261202-02-P1 has no blank wells at timepoint 4 (the SOP requires blanks on every plate) |
| WARNING | data/UW/C1-UW-bobbyqc/raw/sizes_C1-UW-bobbyqc.csv |  |  | 1 sample well(s) have no size: 20261202 1 B6 |
| WARNING | data/UW/C1-UW-bobbyqc/raw/temperature_C1-UW-bobbyqc.csv |  |  | 1 plate(s) have no temperature readings: 20261202 2 |

## Resazurin runs

| run_id | run_date | temp_c | format | plates | timepoints_h | sample_wells | blank_wells | reads_flagged | operator | plate_reader | gear | site | oyster_source | qc_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UW-RZ-20261202-01 | 2026-12-02 | 20 | 24_well | 1 | 0, 1, 2, 3, 4 | 14 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 9 |
| UW-RZ-20261202-02 | 2026-12-02 | 36 | 24_well | 2 | 0, 1, 2, 3, 4 | 26 | 4 | 0 | NA | Agilent BioTek Synergy HTX | NA | NA | NA | 9 |

Required run fields still `NA` (the validator allows these only when the run is flagged 4 or 9):

| run_id | missing |
|---|---|
| UW-RZ-20261202-01 | gain |
| UW-RZ-20261202-02 | gain |

**SOP deviations**

| run_id | sop_deviations |
|---|---|
| UW-RZ-20261202-01 | none |
| UW-RZ-20261202-02 | none |

### Raw fluorescence by plate

![raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png](data_report_C1-UW-bobbyqc_20261203_files/raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png)

## Incubation temperatures

From the temperature log: 32 readings. Points are single readings, the line is each plate's mean, the dashed line is the target from the plate metadata sheet, and the band is ±2 °C.

![temperature_by_run_C1-UW-bobbyqc.png](data_report_C1-UW-bobbyqc_20261203_files/temperature_by_run_C1-UW-bobbyqc.png)

| run | plates | timepoints | readings | target_c | mean_c | range_c | max_deviation_c | check |
|---|---|---|---|---|---|---|---|---|
| 12/2/2026 (no run) | 1 | 5 | 20 |  | 35.97 | 35.6 to 36.3 |  | ok |
| UW-RZ-20261202-01 | 1 | 3 | 12 | 20 | 19.99 | 19.7 to 20.4 | -0.1 | ok |

Every plate stayed within the tolerance of its target at every timepoint.

Every plate and timepoint: [temperature_summary_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/temperature_summary_C1-UW-bobbyqc.csv).

## Quality control

158 record(s) are flagged 3, 4 or 9. The full list is in [qc_flagged_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/qc_flagged_C1-UW-bobbyqc.csv).

| table | qc_flag | reason (notes) | records |
|---|---|---|---|
| resazurin_summary | 9 | AUC could not be computed | 6 |
| resazurin_curve_features | 4 | no shell_length_mm for this animal; plate consistency check failed | 6 |
| resazurin_summary | 4 | no shell_length_mm for this animal; plate consistency check failed | 6 |
| resazurin_curve_features | 4 | plate consistency check failed | 28 |
| resazurin_summary | 4 | plate consistency check failed | 14 |
| resazurin_runs | 9 | plates: 1 = P1; 2 = P2; built from 8 export(s) started 20261202 (grid); no clock time i... | 1 |
| resazurin_runs | 9 | plates: 1 = P1; built from 5 export(s) started 20261202 (grid); no clock time in the ex... | 1 |
| resazurin_metabolism | 4 | see resazurin_summary for this animal | 60 |
| resazurin_metabolism | 9 | see resazurin_summary for this animal | 35 |
| resazurin_summary | 9 | several measurements match this unit; add measurement_id to the reads | 1 |

## Results

Each animal's AUC of `corrected_fc`. 14 animal(s) analysed; 26 left out because they are flagged 4 or 9 or have no AUC. Groups: `temp_c`, `treatment`, `family_id`.

![curves_mean_by_group_C1-UW-bobbyqc.png](data_report_C1-UW-bobbyqc_20261203_files/curves_mean_by_group_C1-UW-bobbyqc.png)

![auc_by_group_C1-UW-bobbyqc.png](data_report_C1-UW-bobbyqc_20261203_files/auc_by_group_C1-UW-bobbyqc.png)

### AUC by group

| group_by | group | n | mean_auc | sd | se | median | min | max |
|---|---|---|---|---|---|---|---|---|
| group | temp_c 20 · treatment control · family_id C1-UW-F001 | 2 | 0.256 | 0.4537 | 0.3208 | 0.256 | -0.06482 | 0.5768 |
| group | temp_c 20 · treatment control · family_id C1-UW-F002 | 2 | 1.526 | 1.113 | 0.7869 | 1.526 | 0.7392 | 2.313 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | 3 | 1.825 | 0.4475 | 0.2583 | 2.036 | 1.312 | 2.129 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | 3 | 1.073 | 0.2586 | 0.1493 | 0.9694 | 0.883 | 1.368 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | 1 | 1.202 |  |  | 1.202 | 1.202 | 1.202 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | 1 | 0.8987 |  |  | 0.8987 | 0.8987 | 0.8987 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | 1 | 2.466 |  |  | 2.466 | 2.466 | 2.466 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | 1 | 1.677 |  |  | 1.677 | 1.677 | 1.677 |
| temp_c | 20 | 14 | 1.322 | 0.729 | 0.1948 | 1.257 | -0.06482 | 2.466 |
| treatment | control | 10 | 1.226 | 0.7593 | 0.2401 | 1.141 | -0.06482 | 2.313 |
| treatment | heat-hardened | 4 | 1.561 | 0.6831 | 0.3415 | 1.44 | 0.8987 | 2.466 |
| family_id | C1-UW-F001 | 3 | 0.5713 | 0.6334 | 0.3657 | 0.5768 | -0.06482 | 1.202 |
| family_id | C1-UW-F002 | 3 | 1.317 | 0.8663 | 0.5002 | 0.8987 | 0.7392 | 2.313 |
| family_id | C1-UW-F003 | 4 | 1.986 | 0.4858 | 0.2429 | 2.082 | 1.312 | 2.466 |
| family_id | C1-UW-F004 | 4 | 1.224 | 0.3684 | 0.1842 | 1.169 | 0.883 | 1.677 |

### ANOVA

Model: `y ~ treatment * family_id`

| stratum | term | df | sum_sq | mean_sq | F | p |
|---|---|---|---|---|---|---|
|  | treatment | 1 | 0.3203 | 0.3203 | 0.9715 | 0.362 |
|  | family_id | 3 | 3.633 | 1.211 | 3.672 | 0.082 |
|  | treatment:family_id | 3 | 0.9768 | 0.3256 | 0.9874 | 0.459 |
|  | Residuals | 6 | 1.979 | 0.3298 |  |  |

### Pairwise comparisons (t-tests, Holm-adjusted)

| factor | level_a | level_b | mean_diff | p_holm |
|---|---|---|---|---|
| treatment | heat-hardened | control | 0.3348 | 0.460 |
| family_id | C1-UW-F002 | C1-UW-F001 | 0.7457 | 0.597 |
| family_id | C1-UW-F003 | C1-UW-F001 | 1.414 | 0.060 |
| family_id | C1-UW-F004 | C1-UW-F001 | 0.6531 | 0.597 |
| family_id | C1-UW-F003 | C1-UW-F002 | 0.6685 | 0.597 |
| family_id | C1-UW-F004 | C1-UW-F002 | -0.09261 | 0.840 |
| family_id | C1-UW-F004 | C1-UW-F003 | -0.7612 | 0.477 |
| group | temp_c 20 · treatment control · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 1.27 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 1.569 | 0.653 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.8174 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.9459 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F001 | 0.6427 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F001 | 2.21 | 0.560 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F001 | 1.421 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.2993 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.4527 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.3242 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F002 | -0.6274 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.9397 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F002 | 0.1511 | 1.000 |
| group | temp_c 20 · treatment control · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.752 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.6235 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.9267 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F003 | 0.6404 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F003 | -0.1482 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | temp_c 20 · treatment control · family_id C1-UW-F004 | 0.1285 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment control · family_id C1-UW-F004 | -0.1747 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment control · family_id C1-UW-F004 | 1.392 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment control · family_id C1-UW-F004 | 0.6038 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | -0.3032 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | 1.264 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment heat-hardened · family_id C1-UW-F001 | 0.4753 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | 1.567 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment heat-hardened · family_id C1-UW-F002 | 0.7785 | 1.000 |
| group | temp_c 20 · treatment heat-hardened · family_id C1-UW-F004 | temp_c 20 · treatment heat-hardened · family_id C1-UW-F003 | -0.7886 | 1.000 |

## All outputs

Tables and figures for the current data are in [outputs/analysis/UW/C1-UW-bobbyqc/](../../../../outputs/analysis/UW/C1-UW-bobbyqc/README.md).

- [qc_flagged_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/qc_flagged_C1-UW-bobbyqc.csv)
- [runs_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/runs_C1-UW-bobbyqc.csv)
- [analysis_data_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/analysis_data_C1-UW-bobbyqc.csv)
- [auc_by_group_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/auc_by_group_C1-UW-bobbyqc.csv)
- [curve_features_by_group_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/curve_features_by_group_C1-UW-bobbyqc.csv)
- [trajectory_classes_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/trajectory_classes_C1-UW-bobbyqc.csv)
- [anova_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/anova_C1-UW-bobbyqc.csv)
- [pairwise_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/pairwise_C1-UW-bobbyqc.csv)
- [temperature_readings_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/temperature_readings_C1-UW-bobbyqc.csv)
- [temperature_summary_C1-UW-bobbyqc.csv](../../../../outputs/analysis/UW/C1-UW-bobbyqc/tables/temperature_summary_C1-UW-bobbyqc.csv)
- [raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/raw_rfu_by_plate_C1-UW-bobbyqc_20261202.png)
- [curves_individual_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/curves_individual_C1-UW-bobbyqc.png)
- [curves_mean_by_group_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/curves_mean_by_group_C1-UW-bobbyqc.png)
- [auc_by_group_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/auc_by_group_C1-UW-bobbyqc.png)
- [auc_by_plate_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/auc_by_plate_C1-UW-bobbyqc.png)
- [temperature_by_run_C1-UW-bobbyqc.png](../../../../outputs/analysis/UW/C1-UW-bobbyqc/figures/temperature_by_run_C1-UW-bobbyqc.png)

## Data files used

- [data/UW/C1-UW-bobbyqc/processed/measurements_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/measurements_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_curve_features_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_curve_features_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_metabolism_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_metabolism_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_reads_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_runs_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_runs_C1-UW-bobbyqc_20261202_v1.csv)
- [data/UW/C1-UW-bobbyqc/processed/resazurin_summary_C1-UW-bobbyqc_20261202_v1.csv](../../../../data/UW/C1-UW-bobbyqc/processed/resazurin_summary_C1-UW-bobbyqc_20261202_v1.csv)

