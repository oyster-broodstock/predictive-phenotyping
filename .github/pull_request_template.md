<!-- Title: <EXPERIMENT_ID> <what> <date>, e.g. C1-VIMS-heatpriming resazurin run 20261111
     Help: docs/upload_guide.md. Adding an analysis script instead of data? Replace everything below with what it does and where it is. -->

## What is in this upload

- **Experiment ID:** <!-- e.g. C1-VIMS-heatpriming -->
- **Plates and dates:** <!-- e.g. 6 plates started 20261111, 9 reads each -->
- **Deviations from the SOP:** <!-- copy sop_deviations from the Runs tab, or write: none -->
- **Drive folder** (photos, ImageJ outlines, randomization file): <!-- link -->
- **Anything the reviewer should know:** <!-- e.g. plate P04 read twice at T1, file marked EXCLUDED; or which merged file you corrected, and why -->

## Checklist

- [ ] Plate-reader files and `datasheet_<EXPERIMENT_ID>.xlsx` are directly in `data/<NODE>/<EXPERIMENT_ID>/raw/`
- [ ] The datasheet's yellow columns are filled in, and `signed_off_by` is the site assay lead
- [ ] A new experiment has a row in `metadata/experiments.csv` and a `README.md`
- [ ] The robot's comment below is ✅ or ⚠️ (if ❌: fix what it lists and upload again to this branch)

<!-- Reviewer (data manager): read the warnings, check the data report in outputs/data_reports/ (runs, plates, oysters, raw-fluorescence figure, temperatures, Resazurin SOP checks), and that the Drive link works. -->
