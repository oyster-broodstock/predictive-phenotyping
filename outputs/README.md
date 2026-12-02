# outputs/

Results you can read on GitHub without running any code. Everything here is written by code; don't edit it by hand.

```
outputs/
├── analysis/
│   ├── <NODE>/<EXPERIMENT_ID>/        one folder per experiment, mirroring data/<NODE>/<EXPERIMENT_ID>/
│   │   ├── README.md                  what is here, when it was made and from which data files
│   │   ├── raw/<YYYYMMDD>/            raw-fluorescence QC figure for each dated raw folder
│   │   ├── tables/                    statistics tables (.csv)
│   │   └── figures/                   figures (.png)
│   └── project/resazurin/             across experiments: family statistics and phenotype prediction (code/resazurin/analyze.Rmd)
├── data_reports/
│   └── <NODE>/<EXPERIMENT_ID>/
│       ├── README.md                  list of reports, newest first
│       ├── data_report_<EXPERIMENT_ID>_<YYYYMMDD>.md
│       └── data_report_<EXPERIMENT_ID>_<YYYYMMDD>_files/   that report's figures
└── html/                              knitted notebooks (not committed)
```

- `analysis/<NODE>/<EXPERIMENT_ID>/` always shows the **current** data: it is replaced every time `code/experiment_report.Rmd` runs.
- `data_reports/` keeps **every** dated report, so you can see what an experiment's data looked like on any date. A second run on the same day replaces that day's report.
- Both are updated automatically on pull requests that add data (the **Experiment reports** workflow), or by knitting `code/experiment_report.Rmd`.

> **MOCK DATA.** The current outputs were made from the synthetic data in `data/` and mean nothing.
