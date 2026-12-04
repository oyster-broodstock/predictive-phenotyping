# <EXPERIMENT_ID>

<!-- Copy this file to data/<NODE>/<EXPERIMENT_ID>/README.md and fill in every section.
     Write for someone reading it in five years who was not in the room. -->

| | |
|---|---|
| **Experiment ID** | C1-NODE-shortname |
| **Title** | |
| **Node** | |
| **Contact (initials)** | |
| **Cycle** | C1 |
| **Dates** | YYYY-MM-DD to YYYY-MM-DD |
| **SOP version(s)** | e.g. Resazurin SOP v0.1 |
| **Status** | planned / in_progress / complete |
| **Drive folder** | <link to Drive: photos, ImageJ outlines, randomization file, notebook scans> |

## Purpose

What question this experiment answers, in two or three sentences.

## Animals

Which oysters (species, life stage, families, cohort, source; the node's gear, site and oyster source are in `metadata/nodes/<NODE>.csv`), how many, how they were selected.

## Design

Treatments, assay temperature, plates or cups, timepoints, replication, and how families, plate loading and incubator positions were randomized (SOP 9.1). The plate map itself is on the datasheet's Wells tab.

## Files

| file | contents |
|---|---|
| `raw/...` | everything uploaded: plate-reader exports and `datasheet_<EXPERIMENT_ID>.xlsx` |
| `size_photos/...` | optional: a few size photos for reference (all originals on Drive) |
| `processed/...` | produced by `pipeline/...` version ... |

Data reports and figures: `outputs/data_reports/<NODE>/<EXPERIMENT_ID>/` and `outputs/analysis/<NODE>/<EXPERIMENT_ID>/`.

## Deviations from the SOP

Summarize every deviation (the detail is in the `sop_deviations` column), or write "None".

## Data quality

Anything flagged 3 (suspect) or 4 (fail), and why.

## Change log

- YYYY-MM-DD: v1 submitted (PR #...)
