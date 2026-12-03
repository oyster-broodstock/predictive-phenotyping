# C1-VIMS-tumbledemo

| | |
|---|---|
| **Experiment ID** | C1-VIMS-tumbledemo |
| **Title** | USDA team demo: tumbled vs not-tumbled oysters at 36 °C and room temperature (~24 °C) |
| **Node** | VIMS |
| **Contact (operator_id)** | VIMS-OP01 (placeholder; confirm who ran it) |
| **Cycle** | C1 |
| **Dates** | 2026-11-12 |
| **SOP / protocol version(s)** | Resazurin SOP 1.0.0, 12-well plate demo |
| **Status** | complete |
| **Drive folder** | NA |

## Purpose

A demonstration run for the USDA team showing the resazurin assay on oysters that were or were not tumbled, at two incubation temperatures. It is real data, but a demo, not a designed experiment.

## Animals

Oysters in 12-well plates, one oyster per well, 9 per plate, 108 in total. The gear units, families and shell sizes were not recorded. The plate metadata sheet's `unit_id` column holds two placeholder labels, `C1-VIMS-ATL-YRK-U101` (not tumbled) and `C1-VIMS-ATL-YRK-U102` (tumbled); the groups are analysed from its `tumbled` column. Gear, site and oyster source belong in `metadata/nodes/VIMS.csv`.

## Design

From VIMS's plate and treatment sheet (`USDA-CAP-MetaData.xlsx`, 11/12/26, kept on Drive), now in the plate metadata sheet:

- 12 plates, read at T0, T1, T2 and T3 (nominal hours from the file names).
- Column 1 (A1, B1, C1) is blanks on every plate.
- Columns 2-4: odd-numbered plates are not tumbled / tumbled / not tumbled; even-numbered plates are tumbled / not tumbled / tumbled.
- Plates 1, 2, 5, 6, 9 and 10 were incubated at 36 °C (run `VIMS-RZ-20261112-01`); plates 3, 4, 7, 8, 11 and 12 at room temperature, ~24 °C (run `VIMS-RZ-20261112-02`).

Tumbling (`tumbled`) and temperature (`temperature_c`) are columns of the plate metadata sheet, so the data report compares them.

## Files

| file | contents |
|---|---|
| `raw/20261112_plate{1-12}_T{0-3}.xlsx` | Thermo SkanIt plate-reader exports (RFU, Ex 530 / Em 590), renamed from `DemoPlate{n}T{t}.xlsx` |
| `raw/20261112_plate9_T0_EXCLUDED-duplicate-of-plate8-T0.xlsx` | kept as a record, skipped by the code (see Data quality) |
| `raw/plate_metadata_C1-VIMS-tumbledemo.csv` | which oyster group is in each well, the incubation temperature and the run details, made from VIMS's sheet |
| `raw/temperature_C1-VIMS-tumbledemo.csv` | temperature log: 3-5 well temperatures per plate per timepoint (**MOCK: made up for testing the pipeline; replace with the real readings if they exist**) |
| `processed/...` | runs, reads and results, built by `code/resazurin/process.Rmd` |

Data reports and figures: [`outputs/data_reports/VIMS/C1-VIMS-tumbledemo/`](../../../outputs/data_reports/VIMS/C1-VIMS-tumbledemo/README.md) and [`outputs/analysis/VIMS/C1-VIMS-tumbledemo/`](../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/README.md).

## Deviations from the SOP

12-well plates with blanks in column 1 only, and three reads after T0 (the SOP reads longer). No shell sizes, so results use the blank-corrected fold change (`corrected_fc`), not size-normalized metabolism.

## Data quality

- Both runs are flagged 9: the reagent lot, antibiotic, volume and gain were not recorded. **To do: ask VIMS for these, and for the plate reader model, the operator, and where the oysters came from (site, family).**
- `DemoPlate9T0.xlsx` is an exact copy of `DemoPlate8T0.xlsx` (same read time and values), so it was renamed `..._EXCLUDED-duplicate-of-plate8-T0.xlsx` and is skipped. Plate 9 (run 01, P5) therefore has no T0 read and its animals have no curve (flag 9).
- Time is the nominal hour from the file names; the actual reads were at about 0, 0.92, 1.87 and 2.66 h.

## Change log

- 2026-12-01: v1. Exports moved here from `data/VIMS/C1-VIMS-rzpilot/raw/20261125/` and ingested.
- 2026-12-02: converted to the three-file upload: exports renamed `20261112_plate{n}_T{t}.xlsx`, layouts, design file and hand-made run/read tables replaced by one plate metadata sheet; runs and reads now built into `processed/`. VIMS's original sheet moved to Drive.
- 2026-12-02: raw files moved out of `raw/20261112/` into `raw/`; sheet renamed `plate_metadata_C1-VIMS-tumbledemo.csv`.
- 2026-12-02: temperature log `temperature_C1-VIMS-tumbledemo.csv` added (made-up MOCK readings, to test the temperature check).
