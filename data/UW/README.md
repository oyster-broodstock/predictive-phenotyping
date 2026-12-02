# UW data

All UW experiments, one folder per experiment.

Node lead / contact: Steven Roberts (PD; data hub)

## Experiments

- [`C1-UW-rzpilot`](C1-UW-rzpilot/README.md)

## Adding data

1. Register the experiment in `metadata/experiments.csv` (and any new operators / units).
2. Create `data/UW/<EXPERIMENT_ID>/` with a `README.md` (from `docs/templates/experiment_README.md`) and `raw/`.
3. Add each day's files to a dated folder, `raw/<YYYYMMDD>/`, named `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, and open a pull request.

Full steps: [`docs/upload_guide.md`](../../docs/upload_guide.md).
