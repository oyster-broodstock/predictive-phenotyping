# C1-UW-rzqctest

> **MOCK DATA** - synthetic files made by following `docs/upload_guide.md` from start to finish, to test the upload instructions and the automatic checks. Do not analyze or cite.

| | |
|---|---|
| **Experiment ID** | C1-UW-rzqctest |
| **Title** | MOCK: test of the upload instructions and QC (resazurin at 20 and 36 C) |
| **Node** | UW |
| **Contact (initials)** | SR |
| **Cycle** | C1 |
| **Dates** | 2026-12-03 to 2026-12-03 |
| **SOP / protocol version(s)** | Resazurin SOP 1.0.0 |
| **Status** | complete |
| **Drive folder** | NA (mock: no photos or notebook scans exist) |

## Purpose

A made-up resazurin experiment, uploaded the way a new node member would, to find out whether the upload guide can be followed without help and whether the automatic checks and the data report handle an ordinary upload with a few realistic problems in it. No oysters were used and every number is synthetic.

## Animals

None (synthetic). The sheets describe 40 seed oysters from four made-up families (`C1-UW-F001` to `C1-UW-F004`), 10 per family, 8 to 10 mm shell length.

## Design

Two 24-well plates started on 2026-12-03, read at 0, 1, 2, 3 and 4 h.

| plate | incubation | sample wells | blanks |
|---|---|---|---|
| `plate1` | 20 C | 20 (A1-D2) | 4 (D3-D6) |
| `plate2` | 36 C | 20 (A1-D2) | 4 (D3-D6) |

On each plate the four families alternate across the wells, and oysters are either `control` or `heat-hardened` (the `treatment` column), 12 control and 8 heat-hardened per plate.

Problems put in on purpose, each handled the way the upload guide says to:

| what | where | how it is recorded |
|---|---|---|
| Oyster gaping before T0 | `plate1` well B3 | `exclude` = `TRUE` with the reason |
| Plate read at the wrong gain, then read again | `plate2` at 2 h | first export kept as `20261203_plate2_T2_EXCLUDED-wrong-gain.txt` |
| Incubator excursion | `plate2` at 3 h (about 33.4 C, target 36 C) | `sop_deviations`, `run_qc_flag` = `3` and `run_notes`; visible in the temperature log |
| Doubtful shell size | `plate2` well C2 | size `qc_flag` = `3` with the reason |

## Files

| file | contents |
|---|---|
| `raw/20261203_plate1_T0.txt` … `_T4.txt`, `raw/20261203_plate2_T0.txt` … `_T4.txt` | plate-reader exports (Gen5-style text grid, 24-well), one per plate per timepoint |
| `raw/20261203_plate2_T2_EXCLUDED-wrong-gain.txt` | the first 2 h read of `plate2`, at the wrong gain; kept as a record and skipped |
| `raw/plate_metadata_C1-UW-rzqctest.csv` | plate metadata sheet: what is in every well, and the run details |
| `raw/sizes_C1-UW-rzqctest.csv` | size sheet: shell length and width of every oyster |
| `raw/temperature_C1-UW-rzqctest.csv` | temperature log: 4 well temperatures per plate per timepoint |
| `processed/...` | produced by `pipeline/resazurin/process.Rmd` |

Data reports and figures: `outputs/data_reports/UW/C1-UW-rzqctest/` and `outputs/analysis/UW/C1-UW-rzqctest/`.

## Deviations from the SOP

`plate2` only: the incubator door was left ajar before the 3 h read and the plate cooled to about 33.5 C; it was back on target at 4 h. `plate1`: none. (Mock deviation, to test the temperature check.)

## Data quality

- `plate2` run flagged `3` (suspect) for the temperature excursion at 3 h.
- `plate1` B3 excluded: oyster gaping before T0.
- `plate2` C2 shell size flagged `3`: shell chipped during measuring.

## Change log

- 2026-12-03: v1 submitted (mock upload to test the instructions and QC).
