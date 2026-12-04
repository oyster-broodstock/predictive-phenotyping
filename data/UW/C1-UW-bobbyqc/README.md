# C1-UW-bobbyqc

| | |
|---|---|
| **Experiment ID** | C1-UW-bobbyqc |
| **Title** | Bobby's first resazurin run: control vs heat-hardened seed at 20 and 36 C (MOCK) |
| **Node** | UW |
| **Contact (initials)** | BT |
| **Cycle** | C1 |
| **Dates** | 20261202 to 20261202 |
| **SOP / protocol version(s)** | Resazurin SOP 1.0.0 |
| **Status** | complete |
| **Drive folder** | NA |

## Purpose

MOCK DATA. My first resazurin run on my own: do heat-hardened seed respire differently from controls at 20 C and 36 C?

## Animals

40 seed oysters from four families (C1-UW-F001 to C1-UW-F004), 10 per family.

## Design

Two 24-well plates started 2026-12-02 (plate1 at 20 C, plate2 at 36 C), 20 oysters and 4 blanks (D3-D6) per plate, read at 0, 1, 2, 3 and 4 h.

## Files

| file | contents |
|---|---|
| `raw/...` | plate-reader exports, `plate_metadata_C1-UW-bobbyqc.csv`, `sizes_C1-UW-bobbyqc.csv`, `temperature_C1-UW-bobbyqc.csv`, and their corrected `_v2` versions (the pipeline uses `_v2`) |

## Deviations from the SOP

None.

## Data quality

No problems.

## Change log

- 2026-12-02: v1 submitted
- 20261204: corrected the deliberate QC-test mistakes. Renamed two plate-reader files (`plate2_T3.txt` → `20261202_plate2_T3.txt`, `20261202_plate2_4hr.txt` → `20261202_plate2_T4.txt`). Added `_v2` sheets: plate metadata (plate 1 wells C1-C6 set to 20 C like the rest of the plate), sizes (`mm` removed from plate 2 A1-A6; plate 1 `B7` corrected to `B6`), temperature log (` C` removed; plate 2 date `12/2/2026` → `20261202`; operator initials `BT`). Experiment dates in `metadata/experiments.csv` set to 20261202.
