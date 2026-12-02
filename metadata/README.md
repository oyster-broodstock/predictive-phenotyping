# metadata/

> **Uploading data?** You only ever edit the four registries (`experiments.csv`, `units.csv`, and with the data manager `operators.csv` and `instruments.csv`). The [naming and metadata guide](../docs/naming_and_metadata.md#5-starting-a-new-experiment) says what to write in each column. Everything else here is generated, so look but don't edit.

These files define the standards for this repo. The validator (`code/validate.Rmd`) and the pipeline (`code/resazurin/`) read them, so changing a rule here changes what is enforced.

## Source of truth: the EC-reviewed workbook

The **Oyster CAP Data Dictionary** workbook (`Oyster_CAP_Data_Dictionary_v0.1.xlsx`, on Drive) is what the Executive Committee and node leads review. The CSVs below are generated from it, so **do not edit them by hand**:

```bash
pip install openpyxl
python3 code/tools/build_dictionary.py "path/to/Oyster_CAP_Data_Dictionary_vX.Y.xlsx"
```

The build then applies **`dictionary_amendments.csv`**, which holds changes proposed in this repo that are not in the workbook yet. Every amended row has `status = Proposed`. When the EC accepts an amendment into the workbook, delete it from the amendments file. `DICTIONARY_VERSION` records which workbook built the current files.

| file | what it is | edited by |
|---|---|---|
| `data_dictionary.csv` | One row per field: type, unit, format, vocabulary, ID pattern, range, expected value, max length, required (yes/no/cond), access tier, primary key, foreign key, source, status | Generated |
| `tables.csv` | Every table: grain, primary key, who submits it, cadence, destination, and where it lives in the repo (`raw`, `processed`, `metadata/…`, or `never in this repo`) | Generated |
| `vocab.csv` | Controlled vocabularies, including the inline lists from the workbook (named `table.field`) | Generated |
| `id_scheme.csv`, `conventions.csv`, `open_questions.csv` | Copied from the workbook | Generated |
| `dictionary_amendments.csv` | Proposed changes not yet in the workbook | Data manager, via PR |
| `experiments.csv` | Registry of repo experiment IDs | Uploader, in the first PR of an experiment |
| `units.csv` | Interim registry of deployment units → family, site, treatment. Lookups to `deployment_units.unit_id` also check it. | Data manager / producing node |
| `operators.csv` | Person IDs (`UW-OP04`). Names stay in the restricted roster on Drive. | Coordinator |
| `instruments.csv` | Instrument and sensor IDs with make, model and serial. Ingest checks the plate reader's serial against it. | Coordinator |

## How the workbook's rules are enforced

| Workbook column | Validator rule |
|---|---|
| `data_type` | `decimal`, `integer`, `date` (YYYY-MM-DD), `datetime` (ISO 8601 with offset), `boolean` (TRUE/FALSE), `categorical` |
| `vocab:<name>` or `a \| b \| c` | Value must be in `vocab.csv`. Semicolon lists are checked item by item. |
| `ID_Scheme: …`, `{run_id}-P{n}`, `P01-P99`, … | Regular expression in the `pattern` column |
| `0-120`, `>0`, `-90 to 90` | `range` column, written in interval notation: `[0,120]`, `(0,)` |
| `expected 111` | Warning if the value differs from what the SOP expects |
| `max 500 chars` | Maximum length |
| `FK table.field` | The value must exist in that table, or in that registry |
| required `Y` / `N` / `Cond` | `Y`: never blank. `NA` is allowed only when the record's `qc_flag` is 4 (fail) or 9 (missing). Blanks are never valid. |
| access `Restricted` | The field must be `NA` in this repo |
| table that is all Restricted / Confidential | The file is rejected anywhere in `data/` |

## Proposed amendments (in `dictionary_amendments.csv`)

| Change | Why |
|---|---|
| `resazurin_runs.experiment_id` | Links each run to its repo experiment folder |
| `resazurin_runs.sop_deviations` (required; `none` if none) | Deviations are required metadata |
| `resazurin_reads.measurement_id` | Ties a well to the size measurement used to normalize it. Without it, a unit with several measured animals is ambiguous. |
| `resazurin_reads.qc_flag`, `notes` | Overflow/saturated reads and wells excluded in the layout are flagged at ingest |
| `physiology.qc_flag`, `notes` | It was the only lab table without a flag |
| `container_format` code `6_well` | The pipeline reads 96-, 48-, 24-, 12- and 6-well plates |
| New processed tables `resazurin_metabolism`, `resazurin_curve_features` | Pipeline outputs (sormi 01.00 / 03.5) |
| Registries `experiments`, `units`, `operators`, `instruments` | `operators` and `instruments` are the "registry" the ID scheme refers to. `experiments` and `units` serve the repo layout. |

## Differences from the workbook that need an EC decision

- **File names.** The workbook says `{table}_{NODE}_{CYCLE}_{YYYYMMDD}_v{n}.csv`. This repo uses `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, where the experiment ID (`C1-UW-shortname`) already contains the cycle and node. That lets one experiment be one folder and one pull request.
- **`resazurin_summary.auc`.** It is computed as in Huffmyer et al. / sormi: the AUC of blank-corrected fold change divided by size. Its magnitude therefore depends on the size metric chosen (OQ-3).
