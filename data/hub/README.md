# hub data

Cross-node experiments run by the Standardization Coordinator (ring trials, inter-calibration).

Node lead / contact: Standardization Coordinator (interim: Gavery)

## Experiments

- [`C1-HUB-ring1`](C1-HUB-ring1/README.md)

## Adding data

1. Register the experiment in `metadata/experiments.csv` (and any new operators / units).
2. Create `data/hub/<EXPERIMENT_ID>/` with a `README.md` (from `docs/templates/experiment_README.md`) and `raw/`.
3. Add each day's files to a dated folder, `raw/<YYYYMMDD>/`, named `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`, and open a pull request.

Full steps: [`docs/upload_guide.md`](../../docs/upload_guide.md).
