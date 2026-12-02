# C1-UW-rztemptest

| | |
|---|---|
| **Experiment ID** | C1-UW-rztemptest |
| **Title** | TEST: resazurin at six temperatures (21-45 °C) on seed oysters |
| **Node** | UW |
| **Contact (operator_id)** | UW-OP01 (placeholder; confirm) |
| **Cycle** | C1 |
| **Dates** | 2025-06-01 to 2025-08-20 |
| **SOP / protocol version(s)** | Resazurin SOP 1.0.0 (assumed) |
| **Status** | complete |
| **Drive folder** | NA |

## Purpose

A test data set for the upload pipeline: one 96-well plate per temperature, each read at T0-T5. Real 2025 UW plate reads, used here to check that the upload, check and data report steps work.

## Animals

24 oysters per plate (shell length 3.8-17.1 mm), 144 in total. Their gear unit, family and site were not recorded, so they share one placeholder unit, `C1-UW-PAC-NET-U900` (family `POOLED`).

## Design

| Start date | Run | Plate | Temperature |
|---|---|---|---|
| 20250601 | UW-RZ-20250601-01 | plate1 | 32 °C |
| 20250610 | UW-RZ-20250610-01 | plate1 | 21 °C |
| 20250610 | UW-RZ-20250610-02 | plate2 | 37 °C |
| 20250620 | UW-RZ-20250620-01 | plate1 | 42 °C |
| 20250627 | UW-RZ-20250627-01 | plate2 | 26 °C |
| 20250820 | UW-RZ-20250820-01 | plate1 | 45 °C |

Each plate has 24 oysters and 5-6 blanks; the other wells are empty. Temperature is the comparison, taken from each run's `incubation_temp_c`.

## Files

Everything uploaded is directly in `raw/`:

| file | contents |
|---|---|
| `<date>_<temp>C_<plate>_T<h>.txt` | plate-reader exports (530/590), one per plate per hour; the date is the day the plate was started |
| `plate_metadata_C1-UW-rztemptest.csv` | every used well of all five days: date, plate, well, sample or blank, unit, incubation temperature |
| `sizes_C1-UW-rztemptest.csv` | shell length of each oyster, by date, plate and well |
| `temperature_C1-UW-rztemptest.csv` | temperature log: 3-5 well temperatures per plate per timepoint (**MOCK: made up for testing the pipeline; replace with the real readings if they exist**) |

The standard tables (`resazurin_runs`, `resazurin_reads`, `measurements`) and the results are built from these by code into `processed/` and [`outputs/`](../../../outputs/data_reports/UW/C1-UW-rztemptest/README.md). The original `metadata.xlsx` and `size.xlsx` were reformatted into these two sheets and are kept on Drive.

## Deviations from the SOP

Not recorded (test data set).

## Data quality

- All runs are flagged 9: reagent lot, antibiotic, volume and gain were not recorded, and the exports carry no clock time (read times are the date + nominal hours).
- **2025-06-10:** `size.xlsx` lists plate1 at 37 °C and plate2 at 21 °C, but the exports and `metadata.xlsx` say plate1 = 21 °C and plate2 = 37 °C. Sizes were matched by plate label (noted in the size sheet's `notes`). **To check.**
- `metadata.xlsx` writes some well types as `Sample`; read as `sample`.
- The 26 °C plate (2025-06-27) has no T4 read.

## Change log

- 2026-12-02: v1, organised into dated folders with per-day plate metadata and size sheets, as a pipeline test.
- 2026-12-02: back to one flat `raw/` folder for the experiment; the per-day sheets were combined into one plate metadata sheet and one size sheet.
- 2026-12-02: temperature log `temperature_C1-UW-rztemptest.csv` added (made-up MOCK readings, to test the temperature check).
