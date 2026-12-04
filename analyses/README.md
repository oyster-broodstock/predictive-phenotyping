# Analyses: your own scripts

This folder is for **extra analyses** that anyone on the project writes, such as a figure for a talk, a question about one experiment, or a comparison across experiments. Put any R code that is **not** part of the standard pipeline here.

[← Back to the main page](../README.md)

**Contents:** [How the folders differ](#how-the-folders-differ) · [Folder layout](#folder-layout) · [The rules](#the-rules) · [Make a new analysis, step by step](#make-a-new-analysis-step-by-step) · [Which data to start from](#which-data-to-start-from) · [Across experiments](#analyses-across-experiments) · [Changing the pipeline instead](#when-the-pipeline-itself-should-change) · [Tips](#tips)

---

## How the folders differ

| Folder | What it is | Who changes it |
|---|---|---|
| `data/` | The uploaded data and the tables built from it | Uploaders (raw) and the pipeline (processed) |
| `pipeline/` | The **shared** code that checks, processes and reports on every experiment at every node | Data manager only, through a reviewed pull request |
| `outputs/` | The pipeline's results: data reports, tables and figures. **Rewritten on every run** | The pipeline only |
| **`analyses/`** | **Your own scripts and their results.** They read from `data/` and `outputs/` and change nothing else | Anyone |

## Folder layout

```
analyses/
├── README.md                      ← this page
├── _template/
│   └── analysis_TEMPLATE.Rmd      ← copy this to start
├── UW/                            ← one folder per node (ARS, NOAA, TAMU, UW, VIMS)
│   └── C1-UW-rzfamilytest/        ← one folder per experiment (same ID as in data/)
│       ├── auc_vs_size.Rmd           your script
│       ├── auc_vs_size.md            its results page (made by Knit; readable on GitHub)
│       ├── auc_vs_size_files/        figures shown in that page (made by Knit)
│       └── output/                   tables and figures your script saves
└── project/                       ← analyses that use several experiments or nodes
    └── family_auc_all_nodes/
        └── family_auc_all_nodes.Rmd
```

## The rules

1. **Only read the data. Never change it.** Never edit or save files in `data/`, `pipeline/`, `outputs/` or `metadata/` from your script. If you find a mistake in the data, fix it the normal way ([upload guide §6](../docs/upload_guide.md#6-adding-more-later-and-fixing-mistakes)), so everyone's results pick it up.
2. **Start from the pipeline's tables, not the raw plate-reader files.** They are already checked and cleaned, so your numbers will match the official data report ([which tables](#which-data-to-start-from)).
3. **Keep everything for one analysis together** in `analyses/<NODE>/<EXPERIMENT_ID>/`: the `.Rmd`, its results page and an `output/` folder.
4. **Name scripts after what they do:** short, lowercase, underscores, e.g. `auc_vs_size.Rmd` or `family_ranking_talk.Rmd`. Never reuse a name in the same folder.
5. **Use R Markdown (`.Rmd`), not `.R` scripts.** Then the code, notes and results are on one page that anyone can read on GitHub.
6. **One analysis = one branch = one pull request**, as with uploads.
7. **Don't commit copies of data.** Your script reads the data from where it already lives. Only commit tables you made, figures and the results page. Don't commit files over about 50 MB.

## Make a new analysis, step by step

You need R, RStudio and the repo on your computer, either through GitHub Desktop or the terminal ([upload guide, Appendix A](../docs/upload_guide.md#appendix-a-github-desktop)). Once, in RStudio, run `install.packages(c("rmarkdown", "readxl"))`.

**1. Get the latest version and make a branch.** Name the branch `analysis/<EXPERIMENT_ID>-<topic>`, e.g. `analysis/C1-UW-rzfamilytest-auc-vs-size`.

- 🖥 **GitHub Desktop:** **Current Branch → main → Fetch origin** (then **Pull origin** if it appears). Then **Current Branch → New Branch** → type the name → **Create Branch**.
- ⌨️ **Terminal** (in the repo folder):
  ```
  git checkout main
  git pull
  git checkout -b analysis/C1-UW-rzfamilytest-auc-vs-size
  ```

**2. Make your experiment's folder and copy the template into it.** In Finder or File Explorer, open `analyses/<NODE>/`. Make a folder named exactly like the experiment, e.g. `C1-UW-rzfamilytest`. Copy `analyses/_template/analysis_TEMPLATE.Rmd` into it and rename the copy, e.g. `auc_vs_size.Rmd`.

Terminal version:
```
mkdir -p analyses/UW/C1-UW-rzfamilytest
cp analyses/_template/analysis_TEMPLATE.Rmd analyses/UW/C1-UW-rzfamilytest/auc_vs_size.Rmd
```

**3. Open it in RStudio and fill in the top.** Change:

- `title:` to what the analysis asks
- `author:` to your name
- `experiment:` under `params:` to your experiment ID

Then fill in the **About this analysis** section (the question, the status, who to contact).

**4. Knit it once before you change anything.** Click **Knit**. The template loads the experiment's per-oyster table, adds sizes when there are any, and makes an example AUC-by-family plot. This tells you everything is connected. If it stops with *"No pipeline results for … yet"*, the experiment's data haven't been merged and processed yet.

**5. Write your analysis.** Replace the **Analysis** section with your own code. The data are already loaded in `oysters`, one row per oyster. Save tables with `write_csv_std(df, file.path(out_dir, "name.csv"))` and figures with `png(file.path(out_dir, "name.png"), …)`, so they land in `output/`. Write down any choices you make (oysters left out, groupings) under **Notes and decisions**.

**6. Knit again and check the results page.** Knitting writes `<name>.md` (the page GitHub shows), a `<name>_files/` folder for its figures, and your `output/` folder. An `.html` copy is also made, for viewing on your own computer only; it isn't committed.

**7. Commit, push and open a pull request.**

- 🖥 **GitHub Desktop:** tick your files → summary such as *"Add AUC vs size analysis for C1-UW-rzfamilytest"* → **Commit** → **Publish branch** (or **Push origin**) → **Create Pull Request**.
- ⌨️ **Terminal:**
  ```
  git add analyses/UW/C1-UW-rzfamilytest
  git commit -m "Add AUC vs size analysis for C1-UW-rzfamilytest"
  git push -u origin analysis/C1-UW-rzfamilytest-auc-vs-size
  ```
  Then open the pull request on GitHub (the yellow **Compare & pull request** banner).

In the pull request, say what the analysis asks. Analyses don't change any data, so the data reports don't run. The data checks do run, and they should pass. Once someone reviews it, merge it.

**8. Later changes.** Make a new branch, edit the same `.Rmd`, knit, and open another pull request. Git keeps every earlier version, so you don't need `_v2` copies of scripts.

## Which data to start from

**One experiment:** `outputs/analysis/<NODE>/<EXPERIMENT_ID>/tables/`. The template already loads `analysis_data`.

| File | One row per |
|---|---|
| `analysis_data_<EXP>.csv` | oyster: `run_id`, `plate_id`, `well`, `family_id`, treatment groups, `auc_total`, `trajectory_class`, `qc_flag` |
| `auc_by_group_<EXP>.csv`, `anova_<EXP>.csv`, `pairwise_<EXP>.csv` | group / model term / pair of groups |
| `curve_features_by_group_<EXP>.csv`, `trajectory_classes_<EXP>.csv` | group or oyster: curve shape |
| `runs_<EXP>.csv` | run: date, temperature, operator, settings, SOP deviations |
| `temperature_readings_<EXP>.csv`, `temperature_summary_<EXP>.csv` | well temperature reading / plate × timepoint |
| `qc_flagged_<EXP>.csv` | oyster or read flagged in QC |

**Any table, across nodes:** `load_table()` reads every node's files for a dictionary table (newest versions, typed columns). The template loads it for you.

```r
reads <- load_table("resazurin_reads")                        # every plate × well × timepoint
summ  <- load_table("resazurin_summary", nodes = "UW")        # AUC per oyster per run, UW only
meas  <- load_table("measurements")                           # sizes
summ  <- summ[summ$experiment_id == "C1-UW-rzfamilytest", ]   # one experiment
```

**Joining sizes to oysters:** an untagged oyster's `measurement_id` is its `plate_id` and `well` joined by `-` (e.g. `UW-RZ-20250903-01-P1-A1`), so `paste0(plate_id, "-", well)` in `analysis_data` matches it. The template does this.

**Column meanings:** [data dictionary](../metadata/data_dictionary.csv). **QC flags:** 1 pass · 2 not checked · 3 suspect · 4 fail · 9 missing. The template leaves out 4 and 9, as the pipeline does.

## Analyses across experiments

Put these in `analyses/project/<topic>/`, e.g. `analyses/project/family_auc_all_nodes/family_auc_all_nodes.Rmd`. Copy the same template. Instead of one experiment's `analysis_data`, use `load_table()` or read several `outputs/analysis/*/*/tables/analysis_data_*.csv` files. The pipeline's own cross-experiment results (family statistics, phenotype prediction) are in `outputs/analysis/project/resazurin/`.

## When the pipeline itself should change

Sometimes an analysis should become part of every experiment's report, a pipeline step looks wrong, or you need a column the pipeline doesn't make yet. When that happens, **don't copy and edit pipeline code in your analysis folder.** Tell the data manager, or open a separate pull request that changes `pipeline/` and says why. Pipeline changes are reviewed carefully, because they change the results for every node.

## Tips

- **Packages:** you can use any CRAN package (for example ggplot2 or lme4). Load each one at the top of the script with `library()`, and say in **About this analysis** which ones a reader needs to install. The pipeline itself uses only base R; that rule doesn't apply here.
- **Paths:** the template finds the top of the repo itself, so the script works on anyone's computer. Never type paths like `~/Documents/...` or `C:\...`.
- **Re-running after new data:** knit again. The script always reads the current pipeline results.
- **Results with a fixed date:** to keep the data as they were on a given day, note the date in the page. Git history keeps each committed version of the page.
