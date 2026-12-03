<!-- Title: <EXPERIMENT_ID> <what> <date>   e.g.  C1-UW-rzpilot resazurin run 2027-10-21 -->
<!-- Adding an analysis script instead of data? Delete everything below and say what the analysis asks, which experiment(s) it uses, and where it is (analyses/<NODE>/<EXPERIMENT_ID>/). Guide: analyses/README.md -->
<!-- Help for every step (resazurin to-do list, names, error messages): docs/upload_guide.md · codes: metadata/ID_LOG.md
     Fill in each section below. Hints like this one are hidden when the pull request is shown. -->

## What is in this upload

- **Experiment ID:** <!-- e.g. C1-UW-rzpilot (must be in metadata/experiments.csv) -->
- **Node:** <!-- ARS / NOAA / TAMU / UW / VIMS / HUB -->
- **Files added to raw/:** <!-- e.g. 3 plates x 5 timepoints started 2027-10-21, plate metadata sheet, size sheet and temperature log -->
- **Number of oysters / families / plates:**
- **New version of an existing file?** <!-- No / Yes: which file, and why (the old version stays) -->

## Deviations from the SOP

<!-- List every deviation (same text as the sop_deviations column), or write "None". -->

## Supporting files on Drive

<!-- Link the Drive folder with photos, notebook scans and any proprietary instrument files. Readable plate-reader exports go in the experiment's raw/ folder in this PR. The same link goes in the experiment README. -->

## Uploader checklist

- [ ] Files are directly in `data/<NODE>/<EXPERIMENT_ID>/raw/` (no subfolders; a new experiment has its own folder)
- [ ] Plate-reader exports are named `<start date>_plate<n>_T<hours>` (e.g. `20271021_plate1_T0.txt`; keep the start date on a next-day `T24`), and a bad export is renamed with `EXCLUDED` rather than deleted
- [ ] Plate metadata sheet (`plate_metadata_<EXPERIMENT_ID>.csv`): a row for every used well, with the plate's start date, family_id for each oyster and the run details
- [ ] Size sheet (`sizes_<EXPERIMENT_ID>.csv`): a size for every oyster well
- [ ] Temperature log (`temperature_<EXPERIMENT_ID>.csv`): 3-5 well temperatures per plate per timepoint
- [ ] Column names were copied from the templates in `docs/templates/`, not typed
- [ ] Any `run_qc_flag` or size `qc_flag` of 3 or 4 is explained
- [ ] A new experiment is added to `metadata/experiments.csv`, and a change in our plate reader, operator, gear, site or oyster source is a new row in `metadata/nodes/<NODE>.csv`, in this PR
- [ ] The experiment `README.md` is filled in and links to Drive
- [ ] No restricted information (exact coordinates, storage locations, full names: use initials)
- [ ] I did **not** edit any file that is already on `main` (corrections = new `_v{n+1}` file)
- [ ] The **Validate data** check is green (if it is red: *Details* → *Summary* lists every problem; see upload guide §5)

## Reviewer checklist (data manager)

- [ ] Validator passes, and any warnings are understood
- [ ] Values look plausible (ranges, units, blanks vs samples)
- [ ] Deviations and flags are explained well enough for someone reading this in five years
- [ ] Drive link works and the supporting files are there
- [ ] The data report in `outputs/data_reports/` (added by the Experiment reports workflow) shows the expected runs, plates and animals
