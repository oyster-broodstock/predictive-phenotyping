# NOAA data

All NOAA experiments, one folder per experiment.

Node lead / contact: Mac Gavery (R&D lead; interim Standardization Coordinator)

## Experiments

- [`C1-NOAA-rzpilot`](C1-NOAA-rzpilot/README.md)

## Adding data

1. Register the experiment in `metadata/experiments.csv` (and any new operators / units).
2. Create `data/NOAA/<EXPERIMENT_ID>/` with a `README.md` (from `docs/templates/experiment_README.md`) and `raw/`.
3. Add each day's files to a dated folder, `raw/<YYYYMMDD>/`, named `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, and open a pull request.

Full steps: [`docs/upload_guide.md`](../../docs/upload_guide.md).
