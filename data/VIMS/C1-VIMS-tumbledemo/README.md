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

Oysters in 12-well plates, one oyster per well, 9 per plate, 108 in total. The gear units, families and shell sizes were not recorded. `metadata/units.csv` holds two placeholder units so the groups can be analysed: `C1-VIMS-ATL-YRK-U101` (not tumbled) and `C1-VIMS-ATL-YRK-U102` (tumbled). Their site (`ATL-YRK`) and family (`C1-VIMS-F900`, meaning unknown) are placeholders.

## Design

From `raw/20261112/USDA-CAP-MetaData.xlsx` (VIMS, 11/12/26):

- 12 plates, read at T0, T1, T2 and T3 (nominal hours from the file names).
- Column 1 (A1, B1, C1) is blanks on every plate.
- Columns 2-4: odd-numbered plates are not tumbled / tumbled / not tumbled; even-numbered plates are tumbled / not tumbled / tumbled.
- Plates 1, 2, 5, 6, 9 and 10 were incubated at 36 °C (run `VIMS-RZ-20261112-01`); plates 3, 4, 7, 8, 11 and 12 at room temperature, ~24 °C (run `VIMS-RZ-20261112-02`).

The group of each unit is in [`design_C1-VIMS-tumbledemo.csv`](design_C1-VIMS-tumbledemo.csv).

## Files

| file | contents |
|---|---|
| `raw/20261112/DemoPlate{1-12}T{0-3}.xlsx` | Thermo SkanIt plate-reader exports (RFU, Ex 530 / Em 590) |
| `raw/20261112/USDA-CAP-MetaData.xlsx` | VIMS's plate and treatment sheet |
| `raw/20261112/resazurin_layout_C1-VIMS-tumbledemo_20261112_run01.csv`, `..._run02.csv` | plate layouts for the two runs, made from the sheet |
| `raw/20261112/resazurin_runs_C1-VIMS-tumbledemo_20261112_v1.csv` | the two runs, written by `code/resazurin/ingest.Rmd` |
| `raw/20261112/resazurin_reads_C1-VIMS-tumbledemo_20261112_v1.csv` | every well at every timepoint, written by `code/resazurin/ingest.Rmd` |
| `processed/...` | produced by `code/resazurin/process.Rmd` |

Data reports and figures: [`outputs/data_reports/VIMS/C1-VIMS-tumbledemo/`](../../../outputs/data_reports/VIMS/C1-VIMS-tumbledemo/README.md) and [`outputs/analysis/VIMS/C1-VIMS-tumbledemo/`](../../../outputs/analysis/VIMS/C1-VIMS-tumbledemo/README.md).

## Deviations from the SOP

12-well plates with blanks in column 1 only, and three reads after T0 (the SOP reads longer). No shell sizes, so results use the blank-corrected fold change (`corrected_fc`), not size-normalized metabolism.

## Data quality

- Both runs are flagged 9: the reagent lot, antibiotic, volume and gain were not recorded. **To do: ask VIMS for these, and for the plate reader model, the operator, and where the oysters came from (site, family).**
- `DemoPlate9T0.xlsx` is an exact copy of `DemoPlate8T0.xlsx` (same read time and values), so it was left out. Plate 9 (run 01, P5) therefore has no T0 read and its animals have no curve (flag 9).
- Time is the nominal hour from the file names; the actual reads were at about 0, 0.92, 1.87 and 2.66 h.

## Change log

- 2026-12-01: v1. Exports moved here from `data/VIMS/C1-VIMS-rzpilot/raw/20261125/` and ingested.
