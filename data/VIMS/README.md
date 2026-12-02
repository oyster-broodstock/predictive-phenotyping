# VIMS data

All VIMS experiments, one folder per experiment.

Node lead / contact: Hamish Small / Walton

## Experiments

- [`C1-VIMS-rzpilot`](C1-VIMS-rzpilot/README.md)
- [`C1-VIMS-tumbledemo`](C1-VIMS-tumbledemo/README.md): USDA team demo, tumbled vs not tumbled at 36 and ~24 °C (2026-11-12). [Data report](../../outputs/data_reports/VIMS/C1-VIMS-tumbledemo/README.md)

## Adding data

1. Register the experiment in `metadata/experiments.csv` (and any new operators / units).
2. Create `data/VIMS/<EXPERIMENT_ID>/` with a `README.md` (from `docs/templates/experiment_README.md`) and `raw/`.
3. Add each day's files to a dated folder, `raw/<YYYYMMDD>/`, named `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, and open a pull request.

Full steps: [`docs/upload_guide.md`](../../docs/upload_guide.md).
