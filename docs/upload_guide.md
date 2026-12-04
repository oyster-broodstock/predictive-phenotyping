# Upload guide

How to add a resazurin run to the repository, in plain steps. You need a web browser and Excel; no Git, R or code.

[← Back to the main page](../README.md) · Before the run: [assay preparation](assay_preparation.md) · Print: [field sheet (PDF)](resazurin_field_sheet.pdf)

**Contents**

1. [One-time setup](#1-one-time-setup)
2. [What you upload: two things](#2-what-you-upload-two-things)
3. [Fill in the datasheet](#3-fill-in-the-datasheet)
4. [Upload, step by step](#4-upload-step-by-step)
5. [If the check finds a problem](#5-if-the-check-finds-a-problem)
6. [Adding more later, and fixing mistakes](#6-adding-more-later-and-fixing-mistakes)
7. [Names and IDs](#7-names-and-ids)
8. [Quick reference](#8-quick-reference)

Appendices: [A. GitHub Desktop](#appendix-a-github-desktop) · [B. Other data tables](#appendix-b-other-data-tables) · [C. The older upload format](#appendix-c-the-older-upload-format) · [D. GitHub words](#appendix-d-github-words)

---

## 1. One-time setup

1. **Make a GitHub account** at [github.com/signup](https://github.com/signup), with your university email.
2. **Send your username to the lead data manager**, who adds you to the repo. Accept the email invitation.
3. **Bookmark the repo:** `https://github.com/oyster-broodstock/predictive-phenotyping`.

That's all. How it works, in one paragraph: the repo is a shared folder that keeps every version. You never change the official copy (`main`) directly. You upload your files into a **branch** (your own working copy), GitHub opens a **pull request** ("please add my files"), a robot **checks** the files and **comments** with anything to fix, and the data manager **merges** them into `main`. Nothing you do on your branch can break anyone else's data.

## 2. What you upload: two things

Everything for one experiment goes in one folder, `data/<NODE>/<EXPERIMENT_ID>/raw/`, with no folders inside it:

```
data/VIMS/C1-VIMS-heatpriming/raw/
├── 20261111_VIMS_juv_36C_P01_T0.xlsx      ← 1. plate-reader files: one per plate per read
├── 20261111_VIMS_juv_36C_P01_T0.5.xlsx
├── …
├── 20261111_VIMS_juv_36C_P01_T4.xlsx
└── datasheet_C1-VIMS-heatpriming.xlsx     ← 2. the datasheet: everything else about the run
```

**1. Plate-reader files.** Export every read as `.xlsx` or `.csv` (Gen5: export as text, not `.xpt`) and name it as in the SOP (§9.7):

```
<YYYYMMDD>_<Site>_<Stage>_<Temp>_P<##>_T<hours>.xlsx        e.g.  20261111_VIMS_juv_36C_P03_T1.5.xlsx
```

| Part | What to write |
|---|---|
| `YYYYMMDD` (first) | The day the plate was **started** (its T0 read). Keep it on every read of that plate, even a read the next morning |
| `Site_Stage_Temp` | Your site, life stage and temperature (any short text; the pipeline ignores it) |
| `P<##>` | The plate number for that day: `P01`, `P02` … (`plate1` also works) |
| `T<hours>` (last) | Hours since T0: `T0`, `T0.5`, `T1` … `T4` |

A bad file (wrong gain, read twice): don't delete it. Add `EXCLUDED` to its name, e.g. `…_P03_T1_EXCLUDED-read-twice.xlsx`. It's kept as a record and skipped.

**2. The datasheet**, `datasheet_<EXPERIMENT_ID>.xlsx`, from the [template](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/templates/datasheet_TEMPLATE.xlsx). One per experiment ([section 3](#3-fill-in-the-datasheet)).

Photos, ImageJ outlines, notebook scans and the randomization file go in the experiment's **Drive** folder (`Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`), not in `raw/`.

## 3. Fill in the datasheet

The datasheet follows the SOP's run worksheet (Appendix A). Its **Start here** tab explains every column, and each column name has a note when you hover over it. **Yellow columns** must be filled in; grey ones are optional. Copy what you wrote on the [field sheet](resazurin_field_sheet.pdf).

| Tab | One row per | What goes in it |
|---|---|---|
| **Runs** | plate (or one row for all plates of a day, with `plate` empty) | Start date, temperature, life stage, container, SOP version, reagent lots, stock and working-solution IDs, salinity, solution temperature, volume, reader settings (ex/em, gain), incubator, randomization (Y/N), filling times, **SOP deviations** (`none` if none), sign-off |
| **Wells** | used well (blanks and oysters) | Plate map: date, plate, well, `sample` or `blank`, family, treatment (add more columns to compare, e.g. `line`) |
| **Sizes** | oyster | **Projected shell area (mm²)** from ImageJ (SOP §11) and the photo's file name |
| **Temperatures** | plate × read | Time out of the incubator, read time, time back in, temperature in a sentinel well or blank |
| **Survival** | oyster × check | `1` dead (shell stays open after tapping) or `0` alive; `Y` if damaged by handling |

Rules that matter:

- **Dates** `YYYYMMDD` (e.g. `20261111`), the same start date as the file names. The template's date and plate columns are set to text so Excel won't change them.
- **Plate** as in the file names: `P01` (or `1`, or `plate1`).
- **Numbers only** in number columns: `36`, not `36 °C`.
- **Initials**, never names.
- Something went wrong with a well? Put `Y` in `exclude` with a reason; don't delete the row. A run with a problem: `run_qc_flag` `3` (suspect) or `4` (failed) with the reason in `run_notes`.
- Don't rename the tabs or the columns.

## 4. Upload, step by step

On the GitHub website (prefer an app? see [Appendix A](#appendix-a-github-desktop)).

**Step 1. Put your files in one folder** on your computer: all the plate-reader files and the datasheet.

**Step 2. Go to your experiment's folder.** Open the repo → `data` → your node (e.g. `VIMS`).

- **Existing experiment:** open it, then `raw`.
- **New experiment:** stay in the node folder. On your computer, make a folder named with the experiment ID, put a folder named `raw` (with your files) inside it, and next to `raw` a `README.md` copied from the [experiment README template](templates/experiment_README.md).

**Step 3. Upload.** **Add file → Upload files**, drag in your files (or, for a new experiment, the whole experiment folder). Wait until every file is listed. At most 100 files per upload; add the rest in a second batch the same way (see the end of this step).

Under **Commit changes**: write `Add C1-VIMS-heatpriming 2026-11-11`, choose **Create a new branch for this commit and start a pull request**, name the branch `upload/<EXPERIMENT_ID>-<YYYYMMDD>`, and click **Propose changes**.

*More files for the same upload later:* on the repo's front page switch the branch menu to your `upload/…` branch, go to the folder, **Add file → Upload files**, and choose **Commit directly to the `upload/…` branch**.

**Step 4. New experiment only: register it** on the same branch. Switch to your branch, open [`metadata/experiments.csv`](../metadata/experiments.csv), click the pencil ✎, copy the last line onto a new line and change it:

| Column | Example |
|---|---|
| `experiment_id`, `node`, `cycle` | `C1-VIMS-heatpriming`, `VIMS`, `C1` |
| `title` | `Heat-primed vs control juveniles, resazurin at 36 °C` |
| `assays` | `resazurin_runs;resazurin_reads;measurements` |
| `start_date`, `end_date` | `2026-11-11`, `NA` (while it's running) |
| `status` | `in_progress` |
| `contact_operator_id` | Your initials |
| `drive_folder`, `notes` | Link to the Drive folder, or `NA` |

Then **Commit changes… → Commit directly to the `upload/…` branch**. (Edit this file only in GitHub's ✎ editor or a text editor, never Excel: Excel rewrites every date.) If your node's plate reader, operator or oyster source changed, add a row to [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) the same way, with the date it changed in `valid_from`.

**Step 5. Open the pull request.** After Step 3 the form is open (if you closed it: the yellow **Compare & pull request** banner on the front page).

1. **Title:** `<EXPERIMENT_ID> <what> <date>`, e.g. `C1-VIMS-heatpriming resazurin run 2026-11-11`.
2. **Description:** answer the few questions already there.
3. **Create pull request**, and post its link in the project Slack channel.

**Step 6. Read the robot's comment.** Within a few minutes the **Validate data** check posts a comment in the pull request's **Conversation** tab: ✅ all good, ⚠️ passed with warnings to read, or ❌ problems to fix ([section 5](#5-if-the-check-finds-a-problem)). The comment updates itself after every new upload to the branch.

**Step 7. Look at your data report.** The **Experiment reports** check then adds your data report to the branch. Open the **Files changed** tab, find `data_report_<EXPERIMENT_ID>_<date>.md`, and click **⋯ → View file**. Check that the numbers of plates and oysters are right, the raw-fluorescence figure looks sensible (blanks flat, oysters rising), the temperatures stayed near their target, and the **Resazurin SOP checks** (group size, linear phase, survival) look as expected.

**Step 8. The data manager reviews and merges.** You'll get an email if anything needs changing. Once merged, your data are part of the official dataset.

## 5. If the check finds a problem

**Where to look:** the robot's comment in the pull request's **Conversation** tab. It lists every problem in a table: the file (click it to open the file at that row), the row and column, and what's wrong.

```
❌ Data check: 2 problems to fix before this can be merged

Errors: must be fixed
| | File and place                                   | What's wrong                                  |
| 1 | datasheet_C1-VIMS-heatpriming.xlsx, tab Sizes row 14 | No sample well with this date, plate and well on the Wells tab |
| 2 | 20261111_VIMS_juv_36C_P04_T1.xlsx                 | Plate '4' started 20261111 has plate-reader files but no rows on the Wells tab … |
```

- **Errors** (❌) stop the merge. Fix the file on your computer and upload it again to the same branch with the **same name** ([Step 3](#4-upload-step-by-step), *More files for the same upload later*). The check reruns and the comment updates by itself.
- **Warnings** (⚠️) don't stop the merge, but read them: fix what you can, and explain anything expected in the pull request description or in `sop_deviations`.
- **"Errors elsewhere in the repo"** and the folded **"older warnings"** are about files your pull request doesn't touch. Nothing for you to do; post the link in Slack if errors there block your merge.
- The same list is also on the check's page (**Details** next to *Validate data* → **Summary**), and the **Files changed** tab marks problems next to CSV and text files.

**Common messages:**

| The comment says | Fix |
|---|---|
| `Plate-reader file name must start with the date the plate was started` / `without a timepoint at the end of its name` | Rename it, e.g. `20261111_VIMS_juv_36C_P01_T0.xlsx` |
| `Plate-reader files but no datasheet` | Upload `datasheet_<EXPERIMENT_ID>.xlsx` |
| `Plate '…' started … has plate-reader files but no rows on the Wells tab` | Check the Wells tab's `date` and `plate` columns for that plate |
| `Plate '…' on … is on the Wells tab but has no plate-reader files` | Upload that plate's files, or fix its date or plate number |
| `No sample well with this date, plate and well` / `No oyster well with this date, plate and well` | A Sizes or Survival row doesn't match an oyster on the Wells tab |
| `… must be the same for every well of a plate` | A run detail differs within one plate: put it once on the Runs tab |
| `must be a number` / `must be Y or N` / `dead must be 1 … or 0` | Fix the cell (no units, no text) |
| WARNING `Run details the SOP asks for are empty` | Fill in the named columns on the Runs tab |
| WARNING `fewer than 3 blank wells` / `Randomization is required` | The SOP asks for 3-8 blanks per plate and randomization: explain any departure in `sop_deviations` |
| WARNING `plate read(s) have no temperature reading` / `more than 2 °C from their target` | Add the missing temperatures; explain a real excursion in `sop_deviations` |
| WARNING `plate(s) have no T0 file` | Fine if the first read really was later (e.g. `T0.5`); otherwise rename it `T0` |
| `Experiment is not registered` | Do [Step 4](#4-upload-step-by-step) |
| `Experiment folder needs a README.md` | Add `README.md` next to `raw/` |
| `raw/ has no subfolders` / `Only … belong in raw/` | Move the file directly into `raw/`; photos and PDFs go on Drive |
| `Date must be YYYY-MM-DD` (in `experiments.csv`) | Excel changed the dates: fix them in GitHub's ✎ editor |
| `Committed raw file was modified` | You changed an already-merged file: undo it and add a `_v2` ([section 6](#6-adding-more-later-and-fixing-mistakes)) |
| `Missing column` / `Unexpected column` in another table | Paste the template's header row back in ([Appendix B](#appendix-b-other-data-tables)) |

If the comment says **the pipeline tests failed**, the problem is in the code, not your data: post the link in Slack for the data manager.

## 6. Adding more later, and fixing mistakes

Merged files in `raw/` are **never edited**, so there's always a record of what was submitted.

- **Another day of the same experiment:** upload the new plate-reader files to the same `raw/` folder, with a **new datasheet for just the new plates**, named with the new date on the end: `datasheet_C1-VIMS-heatpriming_20261118.xlsx`. All of an experiment's datasheets are combined.
- **A mistake in a merged datasheet:** upload a **complete** corrected copy with `_v2` on the end (`datasheet_C1-VIMS-heatpriming_v2.xlsx`) on a new branch (e.g. `fix/C1-VIMS-heatpriming-sizes`). The highest version is used; v1 stays as the record. Say in the pull request what changed, and add a line to the experiment README's change log.
- **A bad plate-reader file that's already merged:** tell the data manager; they mark it `EXCLUDED`.

## 7. Names and IDs

You make **one code**: the experiment ID. Everything else is either your own label or made by the code.

| What | Write | Example |
|---|---|---|
| Experiment | `C1-<NODE>-<shortname>` (lowercase letters and numbers); check the [ID log](../metadata/ID_LOG.md#experiments) that it's free | `C1-VIMS-heatpriming` |
| Family | Your node's own label (or `C1-<NODE>-F###`) | `F12` |
| Oyster | Nothing: an oyster is its plate and well. A tagged oyster's tag goes in `tag_id` | |
| Plate | `P01`, `P02` … for each start date | `P03` |
| People | Initials | `ASH` |
| Plate reader, gear, site, oyster source | Once per node in [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) | |
| Runs and plate IDs | Made by the code: `{NODE}-RZ-{YYYYMMDD}-{nn}` and `…-P{n}` (plates started the same day at the same temperature are one run) | `VIMS-RZ-20261111-01-P3` |
| Tissue sample | Pre-printed label `C1-<NODE>-S#####` | `C1-UW-S00412` |
| Branch / pull request | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` / `<EXPERIMENT_ID> <what> <date>` | `upload/C1-VIMS-heatpriming-20261111` |

Every code in use and the next free one for each node: [ID log](../metadata/ID_LOG.md). How each is built: [`metadata/id_scheme.csv`](../metadata/id_scheme.csv). Never reuse an ID.

## 8. Quick reference

| | |
|---|---|
| Before the run | [Assay preparation](assay_preparation.md) checklist · print the [field sheet](resazurin_field_sheet.pdf) |
| Where files go | `data/<NODE>/<EXPERIMENT_ID>/raw/` (no subfolders) |
| Plate-reader files | `<start date>_<Site>_<Stage>_<Temp>_P<##>_T<hours>.xlsx` |
| Everything else | `datasheet_<EXPERIMENT_ID>.xlsx` ([template](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/templates/datasheet_TEMPLATE.xlsx)) |
| Photos, outlines, scans | Drive: `Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/` |
| Branch | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` |
| Problems | The robot's comment in the pull request's **Conversation** tab |
| No SOP deviations | `none` |
| QC flags | `1` pass · `2` not checked · `3` suspect · `4` fail · `9` missing (3 and 4 need a reason) |
| Correction after merge | A complete `_v2` file next to v1; never edit v1 |
| Help | Project Slack channel, with your pull request link |

---

## Appendix A. GitHub Desktop

For frequent uploads, or if you also run the R notebooks. Install [GitHub Desktop](https://desktop.github.com), sign in, then **File → Clone repository… → GitHub.com** → `oyster-broodstock/predictive-phenotyping` → **Clone** (it lands in `Documents/GitHub/predictive-phenotyping`).

For each upload:

1. **Current Branch → main → Fetch origin** (then **Pull origin** if offered).
2. **Current Branch → New Branch** `upload/<EXPERIMENT_ID>-<YYYYMMDD>` → **Create Branch** → **Publish branch**.
3. **Repository → Show in Finder / Explorer**; copy your files into `data/<NODE>/<EXPERIMENT_ID>/raw/` (plus `README.md` and the `experiments.csv` row for a new experiment, in a text editor).
4. Check the paths under **Changes**; untick anything you didn't mean to add (`.DS_Store`, `~$…` lock files). Write a summary → **Commit to upload/…** → **Push origin**.
5. **Create Pull Request**, then continue at [Step 5](#4-upload-step-by-step).
6. The report robot adds a commit to your branch: **Fetch origin → Pull origin** before changing anything else. After merging, switch to `main`, pull, and delete the old branch.

To check before opening the pull request: open `pipeline/validate.Rmd` in RStudio and click **Knit** (same checks as the robot).

| You see | Do |
|---|---|
| "Push rejected" / "newer commits on the remote" | **Pull origin**, then **Push origin** |
| You committed to `main` | **Branch → New Branch**, choose **Bring my changes**, push the new branch |
| Merge conflict | Don't fix it yourself: post the link in Slack |

## Appendix B. Other data tables

Tissue samples, physiology and sizes measured without a resazurin run are uploaded as standard tables in the same `raw/` folder.

- Start from the table's template in [`docs/templates/`](templates/) (e.g. [`samples_TEMPLATE.csv`](templates/samples_TEMPLATE.csv)); keep its columns exactly.
- Name it `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v1.csv` (date = day collected), e.g. `samples_C1-UW-heatpriming_20271021_v1.csv`.
- `NA` for anything not measured (no blank cells); dates `YYYY-MM-DD`; numbers without units; values from [`vocab.csv`](../metadata/vocab.csv) copied exactly (`CTRL`, not `control`); `qc_flag` 3 or 4 with a reason in `notes`.
- Save as **CSV UTF-8** (Excel: **File → Save As → CSV UTF-8**). Format date and ID columns as **Text** before typing. Check it in a text editor: one header line, one line per record.

## Appendix C. The older upload format

Uploads before December 2026 used separate CSV sheets instead of the datasheet. They are still read, and you may still use them: `run_sheet_<EXP>.csv` (Runs), `plate_metadata_<EXP>.csv` (Wells; run details may also be columns here), `sizes_<EXP>.csv` (Sizes; `shell_length_mm` is accepted when no area was measured), `temperature_<EXP>.csv` (Temperatures) and `survival_<EXP>.csv` (Survival), with the same columns as the datasheet's tabs ([CSV templates](templates/)). Plate-reader files named `<YYYYMMDD>_plate<n>_T<hours>.txt` work too.

## Appendix D. GitHub words

| Word | Means |
|---|---|
| Repository (repo) | The project folder on GitHub, with its full history |
| `main` | The official, reviewed copy |
| Branch | Your own working copy |
| Commit | Saving a set of changes with a short note |
| Pull request | A request to add your branch to `main`; the checks and review happen there |
| Check | An automatic test on every pull request (✓ / ✗); *Validate data* also comments with what it found |
| Merge | Accepting a pull request |
