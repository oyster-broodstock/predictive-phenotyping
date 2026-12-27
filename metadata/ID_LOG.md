# ID log: every code in use

Built by [`pipeline/id_log.Rmd`](../pipeline/id_log.Rmd) from `metadata/` and the data in `data/`, and rebuilt automatically on every pull request. **Don't edit this page**: change the source file named in the *Where it goes* column below.

[← Back to the main page](../README.md) · How IDs are built: [upload guide §8](../docs/upload_guide.md#8-names-and-ids) · [`id_scheme.csv`](id_scheme.csv)

**Contents:** [How to get a new code](#how-to-get-a-new-code) · [Next free codes](#next-free-codes) · [Experiments](#experiments) · [Node setups](#node-setups) · [Families](#families) · [Resazurin runs](#resazurin-runs) · [Reagent lots](#reagent-lots) · [Tissue samples](#tissue-samples)

## How to get a new code

1. Find the kind of code below and check the list further down that the code you want isn't already taken. **Codes are never reused**, even after an experiment ends.
2. Add a new experiment to `metadata/experiments.csv` **in your upload's pull request**.
3. People, plate readers, gear and sites have **no codes**: write them once in your node's file, `metadata/nodes/<NODE>.csv` ([Node setups](#node-setups)).

| code | pattern | example | who_assigns | where_it_goes |
|---|---|---|---|---|
| Experiment | `C{cycle}-{NODE}-{shortname}` | `C1-UW-heatpriming` | You (check it's not taken below) | [`metadata/experiments.csv`](experiments.csv) |
| Family | `C{cycle}-{NODE}-F{nnn}` (or your own family label) | `C1-UW-F012` | Producing node | the `family_id` column of the plate metadata sheet |
| Tagged animal | `{family_id}-T{nnnn}` | `C1-ARS-F031-T0458` | Producing node | the `animal_id` column / the animal's data table |
| Tissue sample | `C{cycle}-{NODE}-S{nnnnn}` | `C1-UW-S00412` | Pre-printed labels | the `samples` table |
| Resazurin run / plate | `{NODE}-RZ-{YYYYMMDD}-{nn}`, plates `{run_id}-P{n}` | `UW-RZ-20271021-01` | The code, automatically | nothing: built from the plate metadata sheet |
| Oyster in a run / measurement | `{plate_id}-{well}` (tagged: `{animal_id}-{YYYYMMDD}-{nn}`) | `UW-RZ-20271021-01-P3-B4` | The code, automatically | nothing: the code makes it from the plate and well |
| Resazurin reagent lot | as printed on the bottle | `R-27-001A` | Manufacturer | the `reagent_lot` column of the plate metadata sheet |

## Next free codes

The next number for each node, after the highest already used. Family numbers 900-999 are kept for placeholders (oysters whose family wasn't recorded), so they are skipped here.

| node | family_C1 | sample_C1 |
|---|---|---|
| ARS | `C1-ARS-F011` | `C1-ARS-S00001` |
| NOAA | `C1-NOAA-F001` | `C1-NOAA-S00013` |
| TAMU | `C1-TAMU-F006` | `C1-TAMU-S00001` |
| UW | `C1-UW-F005` | `C1-UW-S00013` |
| VIMS | `C1-VIMS-F006` | `C1-VIMS-S00001` |

## Experiments

13 registered, in [`experiments.csv`](experiments.csv).

| experiment_id | node | title | status | start_date | end_date | contact |
|---|---|---|---|---|---|---|
| C1-ARS-rzpilot | ARS | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-22 | 2027-10-22 | ARS-OP04 |
| C1-HUB-ring1 | HUB | Cycle 1 resazurin ring trial RT-C1-1 (MOCK) | complete | 2028-02-15 | 2028-02-15 | HUB-OP01 |
| C1-NOAA-rzpilot | NOAA | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-23 | 2027-10-23 | NOAA-OP04 |
| C1-TAMU-rzpilot | TAMU | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-19 | 2027-10-19 | TAMU-OP04 |
| C1-UW-bobbyqc | UW | MOCK: Bobby's first resazurin run, control vs heat-hardened seed at 20 and 36 C | complete | 2026-12-02 | 2026-12-02 | BT |
| C1-UW-rzfamilytest | UW | TEST: resazurin across families | complete | 2025-09-03 | 2025-09-04 | UW-OP01 |
| C1-UW-rzpilot | UW | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-21 | 2027-10-21 | UW-OP04 |
| C1-UW-rzqctest | UW | MOCK: test of the upload instructions and QC (resazurin at 20 and 36 C) | complete | 2026-12-03 | 2026-12-03 | SR |
| C1-UW-rztemptest | UW | TEST: resazurin at six temperatures (21-45 C) on seed oysters | complete | 2025-06-01 | 2025-08-20 | UW-OP01 |
| C1-UW-rztemptesterl | UW | protocol test | complete | 2026-12-10 | 2026-12-10 | ERL |
| C1-UW-training | UW | Training reassuring assays | complete | 2026-12-23 | 2026-12-23 | SJW |
| C1-VIMS-rzpilot | VIMS | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-20 | 2027-10-20 | VIMS-OP04 |
| C1-VIMS-tumbledemo | VIMS | USDA team demo: tumbled vs not tumbled oysters at 36 and ~24 C (12-well plates) | complete | 2026-11-12 | 2026-11-12 | VIMS-OP01 |

## Node setups

Each node's plate reader, usual operator (initials), gear, site and oyster source, from [`metadata/nodes/`](nodes/). A run uses the row in force on the day its plates were started (latest `valid_from` on or before it); the datasheet's Runs tab overrides it for one run. **Check your node's rows before every upload** ([how](../docs/upload_guide.md#2-check-your-nodes-setup-file)). To change something, **add a row** with a new `valid_from` date, so older runs keep their values; fill in missing (`NA`) values on the existing row.

| node | valid_from | operator | plate_reader | plate_reader_serial | gain | gear_type | site | oyster_source | notes |
|---|---|---|---|---|---|---|---|---|---|
| ARS | 2025-01-01 |  | Agilent BioTek Synergy HTX |  |  |  |  |  | MOCK: placeholder setup; ARS to fill in |
| HUB | 2025-01-01 |  | Agilent BioTek Synergy HTX |  |  |  |  |  | MOCK: placeholder setup for ring trials |
| NOAA | 2025-01-01 |  | Agilent BioTek Synergy HTX |  |  |  |  |  | MOCK: placeholder setup; NOAA to fill in |
| TAMU | 2025-01-01 |  | Agilent BioTek Synergy HTX |  |  |  |  |  | MOCK: placeholder setup; TAMU to fill in |
| UW | 2025-01-01 | 1 | Agilent BioTek Synergy HTX | Agilent Synergy | Default | Farm specific | Puget Sound | General excess |  |
| VIMS | 2025-01-01 |  | Thermo Scientific (model to confirm; writes SkanIt exports) |  |  |  |  |  | From the old instrument registry (VIMS-PR02); confirm model and serial, fill in gear, site and oyster source |

## Families

63 in use, from the `family_id` column of the plate metadata sheets.

| family_id | oysters | experiments |
|---|---|---|
| 35 | 126 | C1-UW-rzfamilytest |
| 36 | 126 | C1-UW-rzfamilytest |
| 37 | 126 | C1-UW-rzfamilytest |
| 38 | 126 | C1-UW-rzfamilytest |
| 39 | 126 | C1-UW-rzfamilytest |
| 42 | 126 | C1-UW-rzfamilytest |
| 43 | 126 | C1-UW-rzfamilytest |
| 48 | 126 | C1-UW-rzfamilytest |
| 52 | 126 | C1-UW-rzfamilytest |
| 53 | 126 | C1-UW-rzfamilytest |
| 57 | 126 | C1-UW-rzfamilytest |
| 60 | 126 | C1-UW-rzfamilytest |
| 62 | 126 | C1-UW-rzfamilytest |
| 65 | 126 | C1-UW-rzfamilytest |
| 66 | 126 | C1-UW-rzfamilytest |
| 67 | 126 | C1-UW-rzfamilytest |
| 68 | 126 | C1-UW-rzfamilytest |
| 69 | 126 | C1-UW-rzfamilytest |
| 70 | 126 | C1-UW-rzfamilytest |
| 71 | 126 | C1-UW-rzfamilytest |
| 72 | 126 | C1-UW-rzfamilytest |
| 73 | 126 | C1-UW-rzfamilytest |
| 74 | 126 | C1-UW-rzfamilytest |
| 76 | 126 | C1-UW-rzfamilytest |
| 77 | 126 | C1-UW-rzfamilytest |
| 80 | 126 | C1-UW-rzfamilytest |
| 82 | 126 | C1-UW-rzfamilytest |
| 83 | 126 | C1-UW-rzfamilytest |
| 84 | 126 | C1-UW-rzfamilytest |
| 85 | 126 | C1-UW-rzfamilytest |
| 86 | 126 | C1-UW-rzfamilytest |
| 87 | 126 | C1-UW-rzfamilytest |
| 88 | 126 | C1-UW-rzfamilytest |
| 89 | 126 | C1-UW-rzfamilytest |
| 91 | 126 | C1-UW-rzfamilytest |
| 92 | 126 | C1-UW-rzfamilytest |
| 93 | 126 | C1-UW-rzfamilytest |
| 96 | 126 | C1-UW-rzfamilytest |
| C1-ARS-F001 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F002 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F003 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F004 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F005 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F006 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F007 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F008 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F009 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-ARS-F010 | 6 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-UW-rzpilot |
| C1-TAMU-F001 | 5 | C1-TAMU-rzpilot |
| C1-TAMU-F002 | 5 | C1-TAMU-rzpilot |
| C1-TAMU-F003 | 5 | C1-TAMU-rzpilot |
| C1-TAMU-F004 | 3 | C1-TAMU-rzpilot |
| C1-TAMU-F005 | 2 | C1-TAMU-rzpilot |
| C1-UW-F001 | 20 | C1-UW-bobbyqc, C1-UW-rzqctest |
| C1-UW-F002 | 20 | C1-UW-bobbyqc, C1-UW-rzqctest |
| C1-UW-F003 | 20 | C1-UW-bobbyqc, C1-UW-rzqctest |
| C1-UW-F004 | 20 | C1-UW-bobbyqc, C1-UW-rzqctest |
| C1-VIMS-F001 | 5 | C1-VIMS-rzpilot |
| C1-VIMS-F002 | 4 | C1-VIMS-rzpilot |
| C1-VIMS-F003 | 4 | C1-VIMS-rzpilot |
| C1-VIMS-F004 | 4 | C1-VIMS-rzpilot |
| C1-VIMS-F005 | 3 | C1-VIMS-rzpilot |
| F12 | 22 | C1-UW-rztemptesterl, C1-UW-training |

## Resazurin runs

Built by the code from each experiment's plate metadata sheet (one per start date and incubation temperature).

| run_id | experiment | date | temp_c | operator | plate_reader | reagent_lot | qc_flag |
|---|---|---|---|---|---|---|---|
| UW-RZ-20250601-01 | C1-UW-rztemptest | 2025-06-01 | 32 | UW-OP01 | UW-PR01 |  | 9 |
| UW-RZ-20250610-01 | C1-UW-rztemptest | 2025-06-10 | 21 | UW-OP01 | UW-PR01 |  | 9 |
| UW-RZ-20250610-02 | C1-UW-rztemptest | 2025-06-10 | 37 | UW-OP01 | UW-PR01 |  | 9 |
| UW-RZ-20250620-01 | C1-UW-rztemptest | 2025-06-20 | 42 | UW-OP01 | UW-PR01 |  | 9 |
| UW-RZ-20250627-01 | C1-UW-rztemptest | 2025-06-27 | 26 | UW-OP01 | UW-PR01 |  | 9 |
| UW-RZ-20250820-01 | C1-UW-rztemptest | 2025-08-20 | 45 | UW-OP01 | UW-PR01 |  | 9 |
| UW-RZ-20250903-01 | C1-UW-rzfamilytest | 2025-09-03 | 36 | UW-OP04 | UW-PR01 | R-27-001A | 2 |
| UW-RZ-20250904-01 | C1-UW-rzfamilytest | 2025-09-04 | 36 | UW-OP04 | UW-PR01 | R-27-001A | 2 |
| VIMS-RZ-20261112-01 | C1-VIMS-tumbledemo | 2026-11-12 | 36 | VIMS-OP01 | VIMS-PR02 |  | 9 |
| VIMS-RZ-20261112-02 | C1-VIMS-tumbledemo | 2026-11-12 | 24 | VIMS-OP01 | VIMS-PR02 |  | 9 |
| UW-RZ-20261202-01 | C1-UW-bobbyqc | 2026-12-02 | 20 |  | Agilent BioTek Synergy HTX | R-26-014A | 9 |
| UW-RZ-20261202-02 | C1-UW-bobbyqc | 2026-12-02 | 36 |  | Agilent BioTek Synergy HTX | R-26-014A | 9 |
| UW-RZ-20261203-01 | C1-UW-rzqctest | 2026-12-03 | 20 |  | Agilent BioTek Synergy HTX | R-26-014B | 9 |
| UW-RZ-20261203-02 | C1-UW-rzqctest | 2026-12-03 | 36 |  | Agilent BioTek Synergy HTX | R-26-014B | 9 |
| UW-RZ-20261210-01 | C1-UW-rztemptesterl | 2026-12-10 | 36 | ERL | Agilent BioTek Synergy HTX | SHBS3736 | 2 |
| UW-RZ-20261223-01 | C1-UW-training | 2026-12-23 | 36 | 1 | Agilent BioTek Synergy HTX | SHBS3736 | 9 |
| TAMU-RZ-20271019-01 | C1-TAMU-rzpilot | 2027-10-19 | 20 |  | Agilent BioTek Synergy HTX | R-27-001A | 2 |
| VIMS-RZ-20271020-01 | C1-VIMS-rzpilot | 2027-10-20 | 20 |  | Thermo Scientific (model to confirm; writes SkanIt exports) | R-27-001A | 3 |
| UW-RZ-20271021-01 | C1-UW-rzpilot | 2027-10-21 | 20 |  | Agilent BioTek Synergy HTX | R-27-001A | 2 |
| ARS-RZ-20271022-01 | C1-ARS-rzpilot | 2027-10-22 | 20 |  | Agilent BioTek Synergy HTX | R-27-001A | 2 |
| NOAA-RZ-20271023-01 | C1-NOAA-rzpilot | 2027-10-23 | 20 |  | Agilent BioTek Synergy HTX | R-27-001A | 2 |
| ARS-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | ARS-OP04 | ARS-PR01 | R-28-002A | 1 |
| NOAA-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | NOAA-OP04 | NOAA-PR01 | R-28-002A | 1 |
| TAMU-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | TAMU-OP04 | TAMU-PR01 | R-28-002A | 1 |
| UW-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | UW-OP04 | UW-PR01 | R-28-002A | 1 |
| VIMS-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | VIMS-OP04 | VIMS-PR01 | R-28-002A | 1 |

## Reagent lots

Resazurin lots used so far, from the `reagent_lot` column of the plate metadata sheets.

| reagent_lot | first_used | last_used | runs | experiments |
|---|---|---|---|---|
| R-26-014A | 2026-12-02 | 2026-12-02 | 2 | C1-UW-bobbyqc |
| R-26-014B | 2026-12-03 | 2026-12-03 | 2 | C1-UW-rzqctest |
| R-27-001A | 2025-09-03 | 2027-10-23 | 7 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-TAMU-rzpilot, C1-UW-rzfamilytest, C1-UW-rzpilot, C1-VIMS-rzpilot |
| R-28-002A | 2028-02-15 | 2028-02-15 | 5 | C1-HUB-ring1 |
| SHBS3736 | 2026-12-10 | 2026-12-23 | 2 | C1-UW-rztemptesterl, C1-UW-training |

## Tissue samples

Ranges of sample IDs used, by node (from the `samples` tables).

| node | samples | first | last |
|---|---|---|---|
| NOAA | 12 | C1-NOAA-S00001 | C1-NOAA-S00012 |
| UW | 12 | C1-UW-S00001 | C1-UW-S00012 |

