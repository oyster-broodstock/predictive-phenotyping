# data/

> **MOCK DATA.** Every file in this directory is synthetic, generated on 2026-11-11 to exercise the folder layout,
> file naming and validator before real Cycle 1 data exist. Values are plausible but meaningless. Do not analyze or cite.
> Replace (do not edit) these files when real submissions arrive; rows carry `notes = MOCK DATA` so stragglers are easy to find.

**Scope:** Resazurin metabolic phenotyping (raw plate reads, run metadata, derived AUC summaries), size measurements, physiology assays and inter-site ring trials.

**Nodes:** All five nodes run resazurin assays. `hub/ring_trials/` holds Coordinator-level ring trial results.

## Layout

```
data/
  <NODE>/
    raw/         files exactly as submitted by the node; never edited after upload
    processed/   outputs of versioned code (record pipeline_version); regenerate, don't hand-edit
  hub/           Coordinator / cross-node tables
```

## Conventions (Oyster CAP Data Dictionary v0.1)

- File names: `{table}_{NODE}_{CYCLE}_{YYYYMMDD}_v{n}.csv` (date = submission date). A correction is a new version file, never an overwrite.
- UTF-8 CSV, one header row with the exact dictionary field names, in dictionary order.
- `NA` for not measured / not applicable; blank cells are invalid in required fields.
- Dates `YYYY-MM-DD`; manual datetimes ISO 8601 with offset; sensor datetimes UTC (`Z`).
- Records are flagged (`qc_flag`, `qartod_flag`), never deleted. A few mock rows carry flag 3/4 on purpose.
- Access tiers: only **Shared** fields belong in this repo. Restricted fields (e.g. exact `lat_dd`/`lon_dd`, `storage_location`) are left `NA` here; Confidential tables never appear.
- IDs follow the dictionary ID_Scheme (e.g. `C1-VIMS-B0007`, `C1-ARS-F031-T0458`, `VIMS-RZ-20271020-01`).

`resazurin_summary` is derived by shared code from `resazurin_reads` (blank-corrected, size-normalized fold change, trapezoidal AUC); the mock values were computed that way.

## Inventory

| file | rows |
|---|---|
| `ARS/processed/resazurin_summary_ARS_C1_20271015_v1.csv` | 20 |
| `ARS/raw/measurements_ARS_C1_20271015_v1.csv` | 20 |
| `ARS/raw/resazurin_reads_ARS_C1_20271015_v1.csv` | 120 |
| `ARS/raw/resazurin_runs_ARS_C1_20271015_v1.csv` | 1 |
| `NOAA/processed/resazurin_summary_NOAA_C1_20271015_v1.csv` | 20 |
| `NOAA/raw/measurements_NOAA_C1_20271015_v1.csv` | 20 |
| `NOAA/raw/physiology_NOAA_C1_20271015_v1.csv` | 36 |
| `NOAA/raw/resazurin_reads_NOAA_C1_20271015_v1.csv` | 120 |
| `NOAA/raw/resazurin_runs_NOAA_C1_20271015_v1.csv` | 1 |
| `NOAA/raw/samples_NOAA_C1_20271015_v1.csv` | 12 |
| `TAMU/processed/resazurin_summary_TAMU_C1_20271015_v1.csv` | 20 |
| `TAMU/raw/measurements_TAMU_C1_20271015_v1.csv` | 20 |
| `TAMU/raw/resazurin_reads_TAMU_C1_20271015_v1.csv` | 120 |
| `TAMU/raw/resazurin_runs_TAMU_C1_20271015_v1.csv` | 1 |
| `UW/processed/resazurin_summary_UW_C1_20271015_v1.csv` | 20 |
| `UW/raw/measurements_UW_C1_20271015_v1.csv` | 20 |
| `UW/raw/physiology_UW_C1_20271015_v1.csv` | 36 |
| `UW/raw/resazurin_reads_UW_C1_20271015_v1.csv` | 120 |
| `UW/raw/resazurin_runs_UW_C1_20271015_v1.csv` | 1 |
| `UW/raw/samples_UW_C1_20271015_v1.csv` | 12 |
| `VIMS/processed/resazurin_summary_VIMS_C1_20271015_v1.csv` | 20 |
| `VIMS/raw/measurements_VIMS_C1_20271015_v1.csv` | 20 |
| `VIMS/raw/resazurin_reads_VIMS_C1_20271015_v1.csv` | 120 |
| `VIMS/raw/resazurin_runs_VIMS_C1_20271015_v1.csv` | 1 |
| `hub/ring_trials/ring_trials_HUB_C1_20280301_v1.csv` | 50 |
