# Naming and metadata guide

How to name everything (IDs, folders, files, branches) and which descriptive information ("metadata") to add, and where. When in doubt, copy an example from this page and change only the parts in `<angle brackets>`.

[← Back to the main page](../README.md) · Related: [Upload guide](upload_guide.md) · [GitHub in plain English](github_basics.md)

**Contents**

1. [IDs](#1-ids)
2. [Folder names](#2-folder-names)
3. [File names](#3-file-names)
4. [Branch and pull request names](#4-branch-and-pull-request-names)
5. [Starting a new experiment](#5-starting-a-new-experiment)
6. [What goes inside a data file](#6-what-goes-inside-a-data-file)
7. [Resazurin metadata: layout, run details and groups](#7-resazurin-metadata-layout-run-details-and-groups)
8. [Working in Excel without breaking things](#8-working-in-excel-without-breaking-things)

---

## 1. IDs

IDs are how records find each other across files and nodes, so they must be typed exactly. Use **capital letters** for codes (`UW`, `RZ`, `ATL`) and the **hyphens** shown. The full list is in [`metadata/id_scheme.csv`](../metadata/id_scheme.csv).

| ID | Pattern | Example | Who makes it |
|---|---|---|---|
| Experiment | `C{cycle}-{NODE}-{shortname}` | `C1-UW-heatpriming` | You (see [section 5](#5-starting-a-new-experiment)) |
| Resazurin run | `{NODE}-RZ-{YYYYMMDD}-{nn}` | `UW-RZ-20271021-01` | You: the date the plates were read, then 01, 02 … for each run that day |
| Plate | `{run_id}-P{n}` | `UW-RZ-20271021-01-P3` | The ingest notebook, automatically |
| Operator (person) | `{NODE}-OP{nn}` | `UW-OP04` | Data manager / Coordinator |
| Instrument | `{NODE}-{TYPE}{nn}` | `UW-PR01` (plate reader) | Data manager / Coordinator |
| Site | `{REGION}-{SITE3}` | `PAC-NET`, `ATL-YRK` | Coordinator |
| Family | `{CYCLE}-{NODE}-F{nnn}` | `C1-VIMS-F012` | Producing node |
| Gear unit | `{CYCLE}-{NODE}-{site_id}-U{nnn}` | `C1-VIMS-ATL-YRK-U045` | Producing node; must match the physical label |
| Tagged animal | `{family_id}-T{nnnn}` | `C1-ARS-F031-T0458` | Producing node |
| Measurement | `{unit_id or animal_id}-{YYYYMMDD}-{nn}` | `C1-UW-PAC-NET-U001-20271021-01` | You: the animal or unit, the date measured, then 01, 02 … |
| Tissue sample | `{CYCLE}-{NODE}-S{nnnnn}` | `C1-UW-S00412` | Pre-printed labels |

**Experiment shortname:** lowercase letters and numbers only, with no spaces, hyphens or underscores. Keep it short and descriptive: `heatpriming`, `rzpilot`, `tumbledemo`, `larvae2027`.

**Never reuse an ID** for something different, even after the original is gone.

---

## 2. Folder names

```
data/<NODE>/<EXPERIMENT_ID>/raw/<YYYYMMDD>/
```

| Level | Name | Example |
|---|---|---|
| Node | `ARS`, `NOAA`, `TAMU`, `UW`, `VIMS`, or `hub` for cross-node work | `UW` |
| Experiment | The experiment ID | `C1-UW-heatpriming` |
| `raw/` | Always this word | `raw` |
| Date folder | `YYYYMMDD`: the day the plates were read or samples were taken. One folder per day. | `20271021` |

- Two runs on the **same day** go in the **same** date folder.
- Data from a **new day** get a **new** date folder, even if they belong to the same experiment.
- Nothing goes directly in `raw/`, and there are no folders inside a date folder.
- `processed/` is written by code. Don't put files there yourself.

---

## 3. File names

```
{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv
```

Build a name in four pieces:

| Piece | Where it comes from | Example |
|---|---|---|
| `{table}` | The table name, exactly as in [`metadata/tables.csv`](../metadata/tables.csv), which is also the template's name | `measurements` |
| `{EXPERIMENT_ID}` | Your experiment ID | `C1-UW-heatpriming` |
| `{YYYYMMDD}` | **The name of the date folder the file sits in** | `20271021` |
| `v{n}` | `v1` for the first version. A correction after merging is `v2`, then `v3` … | `v1` |

Result: `measurements_C1-UW-heatpriming_20271021_v1.csv`, saved in `data/UW/C1-UW-heatpriming/raw/20271021/`.

**Common tables and their file names** (for experiment `C1-UW-heatpriming`, day `20271021`):

| What | File name | Template |
|---|---|---|
| Resazurin run details | `resazurin_runs_C1-UW-heatpriming_20271021_v1.csv` | written by the ingest notebook |
| Resazurin plate reads | `resazurin_reads_C1-UW-heatpriming_20271021_v1.csv` | written by the ingest notebook |
| Shell size and weight | `measurements_C1-UW-heatpriming_20271021_v1.csv` | [`measurements_TEMPLATE.csv`](templates/measurements_TEMPLATE.csv) |
| Tissue samples | `samples_C1-UW-heatpriming_20271021_v1.csv` | [`samples_TEMPLATE.csv`](templates/samples_TEMPLATE.csv) |
| Physiology assays | `physiology_C1-UW-heatpriming_20271021_v1.csv` | [`physiology_TEMPLATE.csv`](templates/physiology_TEMPLATE.csv) |

All templates are in [`docs/templates/`](templates/).

**Other files in a date folder** don't follow the table rule, but should still be easy to recognise:

| What | Suggested name |
|---|---|
| Plate-reader exports | Whatever the instrument writes, as long as it ends in the plate and the hour: `plate-C-T0.txt`, `20271021_round1_T3.txt` or `DemoPlate12T3.xlsx` |
| Plate layout | `resazurin_layout_<EXPERIMENT_ID>_<YYYYMMDD>.csv` (add `_run01`, `_run02` for several runs) |

---

## 4. Branch and pull request names

| What | Pattern | Example |
|---|---|---|
| Branch | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` | `upload/C1-UW-heatpriming-20271021` |
| Branch for a correction | `fix/<EXPERIMENT_ID>-<what>` | `fix/C1-UW-heatpriming-measurements` |
| Commit message | What you did, in a few words | `Add C1-UW-heatpriming run 2027-10-21` |
| Pull request title | `<EXPERIMENT_ID> <what> <date>` | `C1-UW-heatpriming resazurin run 2027-10-21` |

---

## 5. Starting a new experiment

Do these in the **same pull request** as the experiment's first data.

### a. Choose the ID

Pick a shortname (lowercase letters and numbers) and check that the ID isn't already in [`metadata/experiments.csv`](../metadata/experiments.csv).

### b. Add one row to `metadata/experiments.csv`

| Column | What to write | Example |
|---|---|---|
| `experiment_id` | The new ID | `C1-UW-heatpriming` |
| `node` | Your node (`HUB` for cross-node work) | `UW` |
| `cycle` | Production cycle | `C1` |
| `title` | One plain-English line | `Heat-primed vs control seed, resazurin at 30 °C` |
| `assays` | The tables you'll submit, separated by `;` | `resazurin_runs;resazurin_reads;measurements` |
| `start_date` | `YYYY-MM-DD` | `2027-10-21` |
| `end_date` | `YYYY-MM-DD`, or `NA` while it's running | `NA` |
| `status` | `planned`, `in_progress` or `complete` | `in_progress` |
| `contact_operator_id` | The main contact's operator ID | `UW-OP04` |
| `drive_folder` | Link to the Drive folder with photos and scans, or `NA` | `https://drive.google.com/…` |
| `notes` | Anything else, or `NA` | `NA` |

On the website, open the file, click the **pencil** (Edit), go to the last line, and add your row. Copy an existing row and change the values, so the commas stay right. If a value contains a comma, put the whole value in double quotes.

### c. Make sure your IDs are registered

Every operator, instrument and gear unit used in your data must already be listed:

| Registry | Columns | Who adds rows |
|---|---|---|
| [`metadata/operators.csv`](../metadata/operators.csv) | `operator_id, node, role, active` | Data manager (names stay on Drive) |
| [`metadata/instruments.csv`](../metadata/instruments.csv) | `instrument_id, node, type, make, model, serial, notes` | Data manager / Coordinator |
| [`metadata/units.csv`](../metadata/units.csv) | `unit_id, family_id, site_id, priming_treatment, notes` | Producing node, in your pull request (`family_id` may be `POOLED`) |

If one is missing, the check will say *"Value not found in … add it to metadata/… first"*.

### d. Create the experiment README

Copy [`docs/templates/experiment_README.md`](templates/experiment_README.md) to `data/<NODE>/<EXPERIMENT_ID>/README.md` and fill in every section: purpose, animals, design (plate map or treatments), deviations, data quality and a change log. Write for someone reading it in five years who wasn't there. See [`C1-VIMS-tumbledemo/README.md`](../data/VIMS/C1-VIMS-tumbledemo/README.md) for a filled-in example.

### e. Add a line to your node's list

Add the experiment to `data/<NODE>/README.md` under **Experiments**.

---

## 6. What goes inside a data file

| Rule | Why | Example |
|---|---|---|
| **Start from the template.** Don't rename, reorder, add or delete columns. | The check compares the header with the dictionary, column by column | |
| **Write `NA`** for anything not measured or not applicable. **Never leave a cell blank.** | A blank could mean "forgot", but `NA` means "nothing here" | `NA` |
| **Dates are `YYYY-MM-DD`.** | One format everywhere | `2027-10-21` |
| **Date and time** include the UTC offset (sensors use UTC with `Z`) | Nodes are in different time zones | `2027-10-21T09:00:00-07:00` |
| **Numbers only in number columns.** Use `.` for decimals and put no units in cells; the unit is in the column name. | So the numbers can be calculated | `shell_length_mm` = `37.1` |
| **Copy categorical values from [`vocab.csv`](../metadata/vocab.csv)** exactly, including capitals | `CTRL` and `control` would be two different groups | `CTRL`, `IMM-PIC`, `mantle` |
| **People are operator IDs**, never names | Privacy | `UW-OP04` |
| **`qc_flag`**: `1` pass, `2` not checked, `3` suspect, `4` fail, `9` missing | Bad data are flagged, never deleted | |
| **`notes`** must say why for every flag `3` or `4` | So a reader in five years knows | `shell cracked during handling` |
| A **required** column may be `NA` only if that row's `qc_flag` is `4` or `9` | Missing information is marked as missing | |
| **`sop_deviations`**: list every departure from the SOP, or write exactly `none` | Deviations are data | `incubated 4 h instead of 6 h` |
| **Restricted information** (exact coordinates, storage locations, names) is never put in these files | The data are meant to be shared openly | |

To see what a column means, its unit, and whether it's required, find it in [`metadata/data_dictionary.csv`](../metadata/data_dictionary.csv). On GitHub you can search that file with the "Filter" box above the table.

---

## 7. Resazurin metadata: layout, run details and groups

A resazurin day needs three kinds of information besides the plate-reader files.

### The plate layout (which oyster is in which well)

Start from [`resazurin_layout_TEMPLATE.csv`](templates/resazurin_layout_TEMPLATE.csv), one row per used well:

| Column | What | Example |
|---|---|---|
| `plate` | The plate part of the export file name | `C` for `plate-C-T0.txt`; `DemoPlate3` for `DemoPlate3T0.xlsx` |
| `well` | Well position | `A1` |
| `well_type` | `sample`, `blank` or `standard` | `sample` |
| `unit_id` and/or `animal_id` | Which oyster (`NA` for blanks) | `C1-UW-PAC-NET-U001` |
| `measurement_id` | Its size measurement, if measured | `C1-UW-PAC-NET-U001-20271021-01` |
| `exclude`, `exclude_reason` | `TRUE` to flag a bad well, with the reason | `TRUE`, `animal gaping before T0` |

Wells left out of the layout are treated as empty.

### Run details

The ingest notebook asks for these when you run it. If you don't use R, write them in your pull request (see [the upload guide](upload_guide.md#resazurin-runs)):

`run_id`, time zone, operator ID, plate reader ID, protocol version, resazurin lot, resazurin concentration (µg/mL), antibiotic, incubation temperature (°C), volume per well (µL), plate-reader gain (if not in the export), SOP deviations (or `none`).

If some details are unknown, the run is flagged `9` and the missing ones are named in `notes`.

### Groups (optional design file)

Temperature (when runs differ) and priming treatment (from `units.csv`) are picked up automatically. For any other grouping, add `data/<NODE>/<EXPERIMENT_ID>/design_<EXPERIMENT_ID>.csv`. Its first column says what each row is (`unit_id`, `animal_id`, `run_id` or `plate_id`) and every other column is a group:

```
unit_id,tumbled
C1-VIMS-ATL-YRK-U101,no
C1-VIMS-ATL-YRK-U102,yes
```

The data report then compares the groups.

---

## 8. Working in Excel without breaking things

Excel is fine for filling in templates, but it changes data silently when it saves. Follow these rules:

1. **Save as CSV UTF-8:** **File → Save As → File Format: CSV UTF-8 (Comma delimited) (.csv)**. Click **Keep current format** if asked.
2. **Type dates as text** so Excel doesn't change `2027-10-21` into `10/21/27`. Select the date column, **Format Cells → Text**, *before* typing. Check the dates again after saving.
3. **Watch IDs that look like numbers or dates.** Excel turns `01` into `1` and `3-4` into a date. Format those columns as **Text** too.
4. **Don't open and re-save a CSV you didn't change.** Excel may reformat it.
5. **Don't use colours, comments or merged cells** to carry information. They are lost in CSV. Put the information in a column (`notes`, `qc_flag`).
6. **One table per file.** No summary rows, totals or blank lines at the top.

**Check before uploading:** open the CSV in a plain text editor (TextEdit or Notepad). It should look like the template: one header line, then one comma-separated line per record, with `NA` where nothing was measured.
