# ID log: every code in use

Built by [`pipeline/id_log.Rmd`](../pipeline/id_log.Rmd) from the registries in this folder and the data in `data/`, and rebuilt automatically on every pull request. **Don't edit this page**: add or change a code in its registry (the *Register it in* column below).

[← Back to the main page](../README.md) · How IDs are built: [upload guide §7](../docs/upload_guide.md#7-names-and-ids) · [`id_scheme.csv`](id_scheme.csv)

**Contents:** [How to get a new code](#how-to-get-a-new-code) · [Next free codes](#next-free-codes) · [Experiments](#experiments) · [Operators](#operators) · [Instruments](#instruments) · [Gear units](#gear-units) · [Families](#families) · [Sites](#sites) · [Resazurin runs](#resazurin-runs) · [Reagent lots](#reagent-lots) · [Tissue samples](#tissue-samples)

## How to get a new code

1. Find the kind of code below and check the list further down that the code you want isn't already taken. **Codes are never reused**, even after an experiment ends or a person leaves.
2. Codes that a node assigns (experiments, units, families) are added to their registry **in your upload's pull request**. Operator and instrument codes are added by the data manager: post in Slack.
3. Use the code exactly as registered (capitals and hyphens matter). The automatic check rejects codes that aren't registered.

| code | pattern | example | who_assigns | register_it_in |
|---|---|---|---|---|
| Experiment | `C{cycle}-{NODE}-{shortname}` | `C1-UW-heatpriming` | You (check it's not taken below) | [`metadata/experiments.csv`](experiments.csv) |
| Operator (person) | `{NODE}-OP{nn}` | `UW-OP04` | Data manager | [`metadata/operators.csv`](operators.csv) (names stay on Drive) |
| Instrument | `{NODE}-{TYPE}{nn}` (PR = plate reader) | `UW-PR01` | Data manager / Coordinator | [`metadata/instruments.csv`](instruments.csv) |
| Gear unit (optional for resazurin) | `C{cycle}-{NODE}-{site_id}-U{nnn}` | `C1-UW-PAC-NET-U001` | Producing node | [`metadata/units.csv`](units.csv) |
| Family | `C{cycle}-{NODE}-F{nnn}` | `C1-UW-F012` | Producing node | [`metadata/units.csv`](units.csv) (`family_id` column) |
| Site | `{REGION}-{SITE3}` | `PAC-NET` | Coordinator | [`metadata/units.csv`](units.csv) (`site_id` column) |
| Tagged animal | `{family_id}-T{nnnn}` | `C1-ARS-F031-T0458` | Producing node | the animal's data table |
| Tissue sample | `C{cycle}-{NODE}-S{nnnnn}` | `C1-UW-S00412` | Pre-printed labels | the `samples` table |
| Resazurin run / plate | `{NODE}-RZ-{YYYYMMDD}-{nn}`, plates `{run_id}-P{n}` | `UW-RZ-20271021-01` | The code, automatically | nothing: built from the plate metadata sheet |
| Oyster in a run / measurement | `{plate_id}-{well}` (tagged: `{animal_id}-{YYYYMMDD}-{nn}`) | `UW-RZ-20271021-01-P3-B4` | The code, automatically | nothing: the code makes it from the plate and well |
| Resazurin reagent lot | as printed on the bottle | `R-27-001A` | Manufacturer | the `reagent_lot` column of the plate metadata sheet |

## Next free codes

The next number for each node, after the highest already registered. Gear units also need the site part (e.g. `PAC-NET`). Unit and family numbers 900-999 are kept for placeholders (oysters whose source wasn't recorded), so they are skipped here.

| node | operator | plate_reader | gear_unit_C1 | family_C1 | sample_C1 |
|---|---|---|---|---|---|
| ARS | `ARS-OP05` | `ARS-PR02` | `C1-ARS-<site_id>-U021` | `C1-ARS-F011` | `C1-ARS-S00001` |
| NOAA | `NOAA-OP05` | `NOAA-PR03` | `C1-NOAA-<site_id>-U001` | `C1-NOAA-F001` | `C1-NOAA-S00013` |
| TAMU | `TAMU-OP05` | `TAMU-PR02` | `C1-TAMU-<site_id>-U009` | `C1-TAMU-F006` | `C1-TAMU-S00001` |
| UW | `UW-OP05` | `UW-PR03` | `C1-UW-<site_id>-U001` | `C1-UW-F001` | `C1-UW-S00013` |
| VIMS | `VIMS-OP05` | `VIMS-PR03` | `C1-VIMS-<site_id>-U103` | `C1-VIMS-F006` | `C1-VIMS-S00001` |
| HUB | `HUB-OP02` | - | - | - | - |

## Experiments

9 registered, in [`experiments.csv`](experiments.csv).

| experiment_id | node | title | status | start_date | end_date | contact_operator_id |
|---|---|---|---|---|---|---|
| C1-ARS-rzpilot | ARS | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-22 | 2027-10-22 | ARS-OP04 |
| C1-HUB-ring1 | HUB | Cycle 1 resazurin ring trial RT-C1-1 (MOCK) | complete | 2028-02-15 | 2028-02-15 | HUB-OP01 |
| C1-NOAA-rzpilot | NOAA | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-23 | 2027-10-23 | NOAA-OP04 |
| C1-TAMU-rzpilot | TAMU | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-19 | 2027-10-19 | TAMU-OP04 |
| C1-UW-rzfamilytest | UW | TEST: resazurin across families | complete | 2025-09-03 | 2025-09-04 | UW-OP01 |
| C1-UW-rzpilot | UW | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-21 | 2027-10-21 | UW-OP04 |
| C1-UW-rztemptest | UW | TEST: resazurin at six temperatures (21-45 C) on seed oysters | complete | 2025-06-01 | 2025-08-20 | UW-OP01 |
| C1-VIMS-rzpilot | VIMS | Cycle 1 resazurin pilot (MOCK) | complete | 2027-10-20 | 2027-10-20 | VIMS-OP04 |
| C1-VIMS-tumbledemo | VIMS | USDA team demo: tumbled vs not tumbled oysters at 36 and ~24 C (12-well plates) | complete | 2026-11-12 | 2026-11-12 | VIMS-OP01 |

## Operators

8 registered, in [`operators.csv`](operators.csv). Names are kept privately on Drive; only the code goes in data files.

| operator_id | node | role | active | experiments |
|---|---|---|---|---|
| ARS-OP04 | ARS | technician (MOCK) | TRUE | C1-ARS-rzpilot, C1-HUB-ring1 |
| HUB-OP01 | HUB | Standardization Coordinator (MOCK) | TRUE | C1-HUB-ring1 |
| NOAA-OP04 | NOAA | technician (MOCK) | TRUE | C1-HUB-ring1, C1-NOAA-rzpilot |
| TAMU-OP04 | TAMU | technician (MOCK) | TRUE | C1-HUB-ring1, C1-TAMU-rzpilot |
| UW-OP01 | UW | technician (TEST placeholder: confirm who ran C1-UW-rztemptest) | TRUE | C1-UW-rzfamilytest, C1-UW-rztemptest |
| UW-OP04 | UW | technician (MOCK) | TRUE | C1-HUB-ring1, C1-UW-rzfamilytest, C1-UW-rzpilot |
| VIMS-OP01 | VIMS | technician (placeholder: confirm who ran the 2026-11-12 demo) | TRUE | C1-VIMS-tumbledemo |
| VIMS-OP04 | VIMS | technician (MOCK) | TRUE | C1-HUB-ring1, C1-VIMS-rzpilot |

## Instruments

8 registered, in [`instruments.csv`](instruments.csv).

| instrument_id | node | type | make | model | serial | notes | experiments |
|---|---|---|---|---|---|---|---|
| ARS-PR01 | ARS | plate_reader | Agilent BioTek | Synergy HTX |  | MOCK DATA | C1-ARS-rzpilot, C1-HUB-ring1 |
| NOAA-PR01 | NOAA | plate_reader | Agilent BioTek | Synergy HTX |  | MOCK DATA | C1-HUB-ring1, C1-NOAA-rzpilot |
| NOAA-PR02 | NOAA | plate_reader | MOCK | MOCK |  | MOCK DATA; physiology assays |  |
| TAMU-PR01 | TAMU | plate_reader | Agilent BioTek | Synergy HTX |  | MOCK DATA | C1-HUB-ring1, C1-TAMU-rzpilot |
| UW-PR01 | UW | plate_reader | Agilent BioTek | Synergy HTX |  | MOCK DATA | C1-HUB-ring1, C1-UW-rzfamilytest, C1-UW-rzpilot, C1-UW-rztemptest |
| UW-PR02 | UW | plate_reader | MOCK | MOCK |  | MOCK DATA; physiology assays |  |
| VIMS-PR01 | VIMS | plate_reader | Agilent BioTek | Synergy HTX |  | MOCK DATA | C1-HUB-ring1, C1-VIMS-rzpilot |
| VIMS-PR02 | VIMS | plate_reader | Thermo Scientific | unknown (confirm with VIMS) |  | writes SkanIt exports; confirm model and serial | C1-VIMS-tumbledemo |

## Gear units

47 registered, in [`units.csv`](units.csv). Summary by node (see the registry for every unit):

| node | units | first | last | sites | families |
|---|---|---|---|---|---|
| ARS | 20 | C1-ARS-PAC-NET-U001 | C1-ARS-PAC-WIL-U020 | PAC-NET, PAC-WIL | 10 |
| TAMU | 8 | C1-TAMU-GULF-CCB-U001 | C1-TAMU-GULF-P02-U008 | GULF-CCB, GULF-P02 | 5 |
| UW | 1 | C1-UW-PAC-NET-U900 | C1-UW-PAC-NET-U900 | PAC-NET | 1 |
| VIMS | 18 | C1-VIMS-ATL-HUN-U009 | C1-VIMS-ATL-YRK-U102 | ATL-HUN, ATL-YRK | 6 |

## Families

22 in use (from the `family_id` column of `units.csv`; `POOLED` = mixed or unknown families).

| family_id | units | sites |
|---|---|---|
| C1-ARS-F001 | 2 | PAC-NET |
| C1-ARS-F002 | 2 | PAC-NET |
| C1-ARS-F003 | 2 | PAC-NET |
| C1-ARS-F004 | 2 | PAC-NET |
| C1-ARS-F005 | 2 | PAC-NET, PAC-WIL |
| C1-ARS-F006 | 2 | PAC-NET, PAC-WIL |
| C1-ARS-F007 | 2 | PAC-NET, PAC-WIL |
| C1-ARS-F008 | 2 | PAC-NET, PAC-WIL |
| C1-ARS-F009 | 2 | PAC-NET, PAC-WIL |
| C1-ARS-F010 | 2 | PAC-NET, PAC-WIL |
| C1-TAMU-F001 | 2 | GULF-CCB, GULF-P02 |
| C1-TAMU-F002 | 2 | GULF-CCB, GULF-P02 |
| C1-TAMU-F003 | 2 | GULF-CCB, GULF-P02 |
| C1-TAMU-F004 | 1 | GULF-CCB |
| C1-TAMU-F005 | 1 | GULF-P02 |
| C1-VIMS-F001 | 4 | ATL-HUN, ATL-YRK |
| C1-VIMS-F002 | 3 | ATL-HUN, ATL-YRK |
| C1-VIMS-F003 | 3 | ATL-HUN, ATL-YRK |
| C1-VIMS-F004 | 3 | ATL-HUN, ATL-YRK |
| C1-VIMS-F005 | 3 | ATL-HUN, ATL-YRK |
| C1-VIMS-F900 | 2 | ATL-YRK |
| POOLED | 1 | PAC-NET |

## Sites

In use in `units.csv`. New site codes are assigned by the Coordinator.

| site_id | nodes | units |
|---|---|---|
| ATL-HUN | VIMS | 8 |
| ATL-YRK | VIMS | 10 |
| GULF-CCB | TAMU | 4 |
| GULF-P02 | TAMU | 4 |
| PAC-NET | ARS, UW | 15 |
| PAC-WIL | ARS | 6 |

## Resazurin runs

Built by the code from each experiment's plate metadata sheet (one per start date and incubation temperature).

| run_id | experiment | date | temp_c | operator | instrument | reagent_lot | qc_flag |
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
| TAMU-RZ-20271019-01 | C1-TAMU-rzpilot | 2027-10-19 | 20 | TAMU-OP04 | TAMU-PR01 | R-27-001A | 2 |
| VIMS-RZ-20271020-01 | C1-VIMS-rzpilot | 2027-10-20 | 20 | VIMS-OP04 | VIMS-PR01 | R-27-001A | 3 |
| UW-RZ-20271021-01 | C1-UW-rzpilot | 2027-10-21 | 20 | UW-OP04 | UW-PR01 | R-27-001A | 2 |
| ARS-RZ-20271022-01 | C1-ARS-rzpilot | 2027-10-22 | 20 | ARS-OP04 | ARS-PR01 | R-27-001A | 2 |
| NOAA-RZ-20271023-01 | C1-NOAA-rzpilot | 2027-10-23 | 20 | NOAA-OP04 | NOAA-PR01 | R-27-001A | 2 |
| ARS-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | ARS-OP04 | ARS-PR01 | R-28-002A | 1 |
| NOAA-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | NOAA-OP04 | NOAA-PR01 | R-28-002A | 1 |
| TAMU-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | TAMU-OP04 | TAMU-PR01 | R-28-002A | 1 |
| UW-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | UW-OP04 | UW-PR01 | R-28-002A | 1 |
| VIMS-RZ-20280215-01 | C1-HUB-ring1 | 2028-02-15 | 20 | VIMS-OP04 | VIMS-PR01 | R-28-002A | 1 |

## Reagent lots

Resazurin lots used so far, from the `reagent_lot` column of the plate metadata sheets.

| reagent_lot | first_used | last_used | runs | experiments |
|---|---|---|---|---|
| R-27-001A | 2025-09-03 | 2027-10-23 | 7 | C1-ARS-rzpilot, C1-NOAA-rzpilot, C1-TAMU-rzpilot, C1-UW-rzfamilytest, C1-UW-rzpilot, C1-VIMS-rzpilot |
| R-28-002A | 2028-02-15 | 2028-02-15 | 5 | C1-HUB-ring1 |

## Tissue samples

Ranges of sample IDs used, by node (from the `samples` tables).

| node | samples | first | last |
|---|---|---|---|
| NOAA | 12 | C1-NOAA-S00001 | C1-NOAA-S00012 |
| UW | 12 | C1-UW-S00001 | C1-UW-S00012 |

