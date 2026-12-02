<!-- Title: <EXPERIMENT_ID> <what> <date>   e.g.  C1-UW-rzpilot resazurin run 2027-10-21 -->
<!-- First upload? Step-by-step help: docs/upload_guide.md · names and metadata: docs/naming_and_metadata.md
     Fill in each section below. Hints like this one are hidden when the pull request is shown. -->

## What is in this upload

- **Experiment ID:** <!-- e.g. C1-UW-rzpilot (must be in metadata/experiments.csv) -->
- **Node:** <!-- ARS / NOAA / TAMU / UW / VIMS / HUB -->
- **Tables added:** <!-- e.g. resazurin_runs, resazurin_reads, measurements -->
- **Number of animals / units / plates:**
- **New version of an existing file?** <!-- No / Yes: which file, and why (the old version stays) -->

## Deviations from the SOP

<!-- List every deviation (same text as the sop_deviations column), or write "None". -->

## Supporting files on Drive

<!-- Link the Drive folder with photos, notebook scans and any proprietary instrument files. Readable plate-reader exports go in the dated raw folder in this PR. The same link goes in the experiment README. -->

## Uploader checklist

- [ ] Files are in a dated folder, `data/<NODE>/<EXPERIMENT_ID>/raw/<YYYYMMDD>/` (or `processed/` for code output)
- [ ] File names follow `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, with the folder's date
- [ ] Column names and order were copied from the template in `docs/templates/`, not typed
- [ ] `NA` for anything not measured; no blank cells
- [ ] Every `qc_flag` of 3 or 4 has an explanation in `notes`
- [ ] New operators / units / experiments were added to `metadata/` in this PR
- [ ] The experiment `README.md` is filled in and links to Drive
- [ ] No restricted information (exact coordinates, storage locations, names)
- [ ] I did **not** edit any file that is already on `main` (corrections = new `_v{n+1}` file)
- [ ] The **Validate data** check is green (click *Details* if it is red)

## Reviewer checklist (data manager)

- [ ] Validator passes, and any warnings are understood
- [ ] Values look plausible (ranges, units, blanks vs samples)
- [ ] Deviations and flags are explained well enough for someone reading this in five years
- [ ] Drive link works and the supporting files are there
- [ ] The data report in `outputs/data_reports/` (added by the Experiment reports workflow) shows the expected runs, plates and animals
