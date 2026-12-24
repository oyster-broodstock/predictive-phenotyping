# Upload guide

How to add a resazurin run to the repository, in plain steps. You can upload on the GitHub website (nothing to install), with the GitHub Desktop app, or from a terminal: [pick your way](#5-upload-pick-your-way).

[← Back to the main page](../README.md) · The method: [Resazurin SOP](sop/resazurin_SOP.md) · Before the run: [assay preparation](assay_preparation.md) · Print: [field sheet (PDF)](resazurin_field_sheet.pdf)

**Contents**

1. [One-time setup](#1-one-time-setup)
2. [Check your node's setup file](#2-check-your-nodes-setup-file) (before every upload)
3. [What you upload: two things](#3-what-you-upload-two-things)
4. [Fill in the datasheet](#4-fill-in-the-datasheet)
5. [Upload: pick your way](#5-upload-pick-your-way): [website](#5a-github-website) · [GitHub Desktop](#5b-github-desktop) · [terminal](#5c-terminal)
6. [If the check finds a problem](#6-if-the-check-finds-a-problem)
7. [Adding more later, and fixing mistakes](#7-adding-more-later-and-fixing-mistakes)
8. [Names and IDs](#8-names-and-ids)
9. [Quick reference](#9-quick-reference)

Appendices: [A. Other data tables](#appendix-a-other-data-tables) · [B. The older upload format](#appendix-b-the-older-upload-format) · [C. GitHub words](#appendix-c-github-words)

---

## 1. One-time setup

1. **Make a GitHub account** at [github.com/signup](https://github.com/signup), with your university email.
2. **Send your username to the lead data manager**, who adds you to the repo. Accept the email invitation. Upload to a branch of this repo, not to a fork (your own copy under your username): the report robot can't add the data report to a pull request from a fork.
3. **Bookmark the repo:** `https://github.com/oyster-broodstock/predictive-phenotyping`.
4. **Choose how you'll upload** ([section 5](#5-upload-pick-your-way)) and do that way's one-time setup.

How it works, in one paragraph: the repo is a shared folder that keeps every version. You never change the official copy (`main`) directly. You put your files on a **branch** (your own working copy), open a **pull request** ("please add my files"), a robot **checks** the files and **comments** with anything to fix, and the data manager **merges** them into `main`. Nothing you do on your branch can break anyone else's data.

## 2. Check your node's setup file

Each node describes its setup **once**, in its node file, instead of on every datasheet: [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) ([ARS](../metadata/nodes/ARS.csv) · [NOAA](../metadata/nodes/NOAA.csv) · [TAMU](../metadata/nodes/TAMU.csv) · [UW](../metadata/nodes/UW.csv) · [VIMS](../metadata/nodes/VIMS.csv) · [HUB](../metadata/nodes/HUB.csv)). Every run takes its plate reader, usual operator, gear, site and oyster source from the row **in force on the day its plates were started** (the row with the latest `valid_from` on or before that day). If the file is out of date, every run uploaded since is labelled wrong.

**When to check:** before every upload, at the start of each production cycle, and whenever anything below changes. The [ID log](../metadata/ID_LOG.md#node-setups) shows every node's rows in one table.

- [ ] Open your node's file on GitHub and look at its **last row**. Does it describe your setup **on the start date of the plates you're uploading**?

  | Column | Should say | Example |
  |---|---|---|
  | `node` | Your node, as in the file name | `VIMS` |
  | `valid_from` | First day this setup was used, `YYYYMMDD` | `20261101` |
  | `operator` | Initials of who usually runs the plates (the Runs tab's `operator` overrides it for one run) | `HS` |
  | `plate_reader` | Make **and model** (required) | `Thermo Scientific Varioskan LUX` |
  | `plate_reader_serial` | Serial number | `3020-81234` |
  | `gain` | Gain, only if the exports don't record it | `NA` |
  | `gear_type` | What the oysters are held in | `bag`, `upweller`, `tray` |
  | `site` | Where they are held | `ATL-YRK` |
  | `oyster_source` | Hatchery, cohort or broodstock line | `VIMS ABC 2026 cohort` |
  | `notes` | Anything else, or `NA` | `NA` |

- [ ] **Something changed** (a new or borrowed plate reader, a new usual operator, oysters moved to new gear or a new site, a new cohort)? **Add a new row** with the date the change started in `valid_from`. **Don't change the old row**: it still describes the earlier runs.
- [ ] **Something was never filled in** (`NA`, or a note like "to fill in" or "model to confirm")? Fill it in on the existing row. Correcting missing or wrong information is fine; a *change* of setup is a new row.
- [ ] Make the change **on your upload's branch**, in the same pull request, or on its own branch named `node/<NODE>-<YYYYMMDD>`. Edit the file in GitHub's ✎ editor or a text editor. If you use Excel, write dates as `YYYYMMDD` (e.g. `20261101`): Excel rewrites dates with dashes when it saves a CSV, but leaves `YYYYMMDD` alone. Put a value containing a comma in double quotes.

When the node file changes, the robot rebuilds every one of that node's experiments, so their run tables and reports pick up the corrected setup. The SOP's equipment inventory (Appendix B: reader purchase year, service date, software, filters, incubator) is recorded by the site assay lead for the workgroup; the node file needs only the columns above.

## 3. What you upload: two things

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

**2. The datasheet**, `datasheet_<EXPERIMENT_ID>.xlsx`, from the [template](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/templates/datasheet_TEMPLATE.xlsx). One per experiment ([section 4](#4-fill-in-the-datasheet)).

Photos, ImageJ outlines, notebook scans and the randomization file go in the experiment's **Drive** folder (`Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`), not in `raw/`.

**Optional: a few size photos on GitHub** (SOP §11.1). To keep some photos with the data (e.g. an example of each family, or odd animals), put them in a folder named `size_photos` in the experiment folder, **next to** `raw/` (not inside it), and upload them the same way as your other files:

```
data/VIMS/C1-VIMS-heatpriming/
├── README.md
├── raw/            ← plate-reader files + datasheet
└── size_photos/    ← optional: a handful of photos, e.g. P01_A2.jpg
```

Keep it to a few photos (each under 10 MB); all the originals stay on Drive. Nothing in this folder is checked or analyzed: the shell areas come from the datasheet's Sizes tab.

## 4. Fill in the datasheet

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

## 5. Upload: pick your way

All three ways do the same thing. Pick the one you're comfortable with and follow only its section:

| Way | Install anything? | Best for | Instructions |
|---|---|---|---|
| 🌐 **GitHub website** | No | Occasional uploads; anyone new to GitHub | [5a. GitHub website](#5a-github-website) |
| 🖥 **GitHub Desktop** | Yes, a free app | Frequent uploads; people who also run the R notebooks | [5b. GitHub Desktop](#5b-github-desktop) |
| ⌨️ **Terminal** (`git`) | Git (usually already there on a Mac or Linux) | People who use the command line | [5c. Terminal](#5c-terminal) |

Whichever way: one upload = one branch = one pull request, the branch is named `upload/<EXPERIMENT_ID>-<YYYYMMDD>`, and you never work on `main`. Then continue with [5d. After the pull request is open](#5d-after-the-pull-request-is-open).

**A new experiment** needs two extra things on the same branch, whichever way you upload:

- a `README.md` next to `raw/`, copied from the [experiment README template](templates/experiment_README.md);
- a row in [`metadata/experiments.csv`](../metadata/experiments.csv) (copy the last line and change it, in GitHub's ✎ editor, a text editor or Excel; write dates as `YYYYMMDD` so Excel can't change them):

  | Column | Example |
  |---|---|
  | `experiment_id`, `node`, `cycle` | `C1-VIMS-heatpriming`, `VIMS`, `C1` |
  | `title` | `Heat-primed vs control juveniles, resazurin at 36 °C` |
  | `assays` | `resazurin_runs;resazurin_reads;measurements` |
  | `start_date`, `end_date` | `20261111`, `NA` (while it's running). `YYYYMMDD`, no dashes |
  | `status` | `in_progress` |
  | `contact_operator_id` | Your initials |
  | `drive_folder`, `notes` | Link to the Drive folder, or `NA` |

And if your [node file](#2-check-your-nodes-setup-file) needs a change, make it on the same branch too.

### 5a. GitHub website

Nothing to install.

1. **Put your files in one folder** on your computer: all the plate-reader files and the datasheet.
2. **Go to your experiment's folder** on GitHub: the repo → `data` → your node (e.g. `VIMS`).
   - **Existing experiment:** open it, then `raw`.
   - **New experiment:** stay in the node folder. On your computer, make a folder named with the experiment ID, with a folder named `raw` (holding your files) and the `README.md` inside it.
3. **Add file → Upload files**, and drag in your files (or, for a new experiment, the whole experiment folder). Wait until every file is listed; check the paths look like `data/VIMS/C1-VIMS-heatpriming/raw/…`. At most 100 files at a time: add the rest as in step 6.
4. Under **Commit changes**: write `Add C1-VIMS-heatpriming 20261111`, choose **Create a new branch for this commit and start a pull request**, name the branch `upload/<EXPERIMENT_ID>-<YYYYMMDD>`, and click **Propose changes**. The pull request form opens ([5d](#5d-after-the-pull-request-is-open)).
5. **New experiment, or a node file change:** switch the branch menu (top left of the file list) to your `upload/…` branch, open [`metadata/experiments.csv`](../metadata/experiments.csv) (or your node file), click the pencil ✎, make the change, then **Commit changes… → Commit directly to the `upload/…` branch**.
6. **More files for the same upload:** switch the branch menu to your `upload/…` branch, go to the folder, **Add file → Upload files**, and choose **Commit directly to the `upload/…` branch**.

### 5b. GitHub Desktop

**Once:** install [GitHub Desktop](https://desktop.github.com) and sign in (**GitHub Desktop → Settings → Accounts**; Windows: **File → Options → Accounts**). Then **File → Clone repository… → GitHub.com** → `oyster-broodstock/predictive-phenotyping` → **Clone**. It lands in `Documents/GitHub/predictive-phenotyping`, a normal folder.

For each upload:

1. **Current Branch** (top middle) → **main** → **Fetch origin** (top right); click **Pull origin** if it appears.
2. **Current Branch → New Branch**: `upload/<EXPERIMENT_ID>-<YYYYMMDD>` → **Create Branch** → **Publish branch**.
3. **Repository → Show in Finder** (Windows: **Show in Explorer**). Copy your files into `data/<NODE>/<EXPERIMENT_ID>/raw/` (a new experiment: make the folder, with `raw/` and the `README.md`). Edit `metadata/experiments.csv` or your node file in a text editor if needed.
4. Back in GitHub Desktop, check every path under **Changes**; untick anything you didn't mean to add (`.DS_Store`, `~$…` Excel lock files).
5. Bottom left: a summary (`Add C1-VIMS-heatpriming 20261111`) → **Commit to upload/…** → **Push origin**.
6. **Create Pull Request** (or **Branch → Create Pull Request**): the form opens in your browser ([5d](#5d-after-the-pull-request-is-open)).
7. The report robot adds a commit to your branch: **Fetch origin → Pull origin** before changing anything else. After merging: switch to **main**, pull, and delete the old branch (**Branch → Delete…**).

To check before opening the pull request, open `pipeline/validate.Rmd` in RStudio and click **Knit**: the same checks as the robot.

| You see | Do |
|---|---|
| "Push rejected" / "newer commits on the remote" | **Pull origin**, then **Push origin** |
| You committed to `main` | **Branch → New Branch**, choose **Bring my changes**, push the new branch |
| Merge conflict | Don't fix it yourself: post the link in Slack |

### 5c. Terminal

**Once:** check `git --version` (Mac: if it isn't installed, macOS offers to install the developer tools; Windows: install [Git for Windows](https://git-scm.com/download/win)). Then sign in to GitHub from git, either with the [GitHub CLI](https://cli.github.com) (`gh auth login`, then choose HTTPS) or with an [SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh), and clone the repo:

```bash
git config --global user.name "Your Name"            # once per computer
git config --global user.email "you@university.edu"
cd ~/Documents/GitHub                                 # or wherever you keep repos
git clone https://github.com/oyster-broodstock/predictive-phenotyping.git
```

For each upload:

```bash
cd ~/Documents/GitHub/predictive-phenotyping
git switch main && git pull                          # start from the latest main
git switch -c upload/C1-VIMS-heatpriming-20261111    # your branch

mkdir -p data/VIMS/C1-VIMS-heatpriming/raw           # new experiment only (plus its README.md)
cp ~/Desktop/run_20261111/* data/VIMS/C1-VIMS-heatpriming/raw/
# new experiment / node change: edit metadata/experiments.csv or metadata/nodes/VIMS.csv in a text editor

git status                                           # check the list: only your files
git add data/VIMS/C1-VIMS-heatpriming metadata/experiments.csv
git commit -m "Add C1-VIMS-heatpriming 20261111"
git push -u origin upload/C1-VIMS-heatpriming-20261111
```

Then open the pull request: follow the link `git push` prints, or run `gh pr create --fill --base main` with the GitHub CLI ([5d](#5d-after-the-pull-request-is-open)). The report robot adds a commit to your branch, so run `git pull` before changing anything else. To check locally first: `Rscript -e 'rmarkdown::render("pipeline/validate.Rmd", output_dir = "outputs/html")'`, then open `outputs/html/validate.html`.

### 5d. After the pull request is open

1. **Title:** `<EXPERIMENT_ID> <what> <date>`, e.g. `C1-VIMS-heatpriming resazurin run 20261111`. **Description:** answer the few questions already there. **Create pull request**, and post its link in the project Slack channel.
2. **Read the robot's comment.** Within a few minutes the **Validate data** check posts a comment in the pull request's **Conversation** tab: ✅ all good, ⚠️ passed with warnings to read, or ❌ problems to fix ([section 6](#6-if-the-check-finds-a-problem)). Every new push to the branch gets a new comment at the bottom of the conversation; the earlier ones are collapsed as *outdated* (click to expand them).
3. **Look at your data report.** The **Experiment reports** check adds your data report to the branch. Open the **Files changed** tab, find `data_report_<EXPERIMENT_ID>_<date>.md`, and click **⋯ → View file**. Check the numbers of plates and oysters, the raw-fluorescence figure (blanks flat, oysters rising), the temperatures, and the **Resazurin SOP checks** (group size, linear phase, survival).
4. **The data manager reviews and merges.** You'll get an email if anything needs changing. Once merged, your data are part of the official dataset.

### 5e. Fixing files on your branch

To fix a file, correct it and upload it again with the **same name**; it replaces the old one. This works before or after merging (after merging, do it on a new branch; see [section 7](#7-adding-more-later-and-fixing-mistakes)).

- 🌐 Website: switch the branch menu to your `upload/…` branch, go to the folder, **Add file → Upload files**, **Commit directly to the `upload/…` branch**. To remove a file: open it → **⋯ → Delete file** → commit to your branch.
- 🖥 Desktop: **Fetch origin → Pull origin**, replace the file in the repo folder, commit, **Push origin**.
- ⌨️ Terminal: `git pull`, replace the file, `git add`, `git commit -m "Fix sizes"`, `git push`.

The check reruns by itself and posts a new comment with the result; the older one is collapsed.

## 6. If the check finds a problem

**Where to look:** the robot's comment in the pull request's **Conversation** tab. It lists every problem in a table: the file (click it to open the file at that row), the row and column, and what's wrong.

```
❌ Data check: 2 problems to fix before this can be merged

Errors: must be fixed
| | File and place                                   | What's wrong                                  |
| 1 | datasheet_C1-VIMS-heatpriming.xlsx, tab Sizes row 14 | No sample well with this date, plate and well on the Wells tab |
| 2 | 20261111_VIMS_juv_36C_P04_T1.xlsx                 | Plate '4' started 20261111 has plate-reader files but no rows on the Wells tab … |
```

- **Errors** (❌) stop the merge. Fix the file on your computer and upload it again to the same branch with the **same name** ([section 5e](#5e-fixing-files-on-your-branch)). The check reruns by itself and posts a new comment at the bottom of the conversation.
- **Warnings** (⚠️) don't stop the merge, but read them: fix what you can, and explain anything expected in the pull request description or in `sop_deviations`.
- **A warning you know about and won't fix** (e.g. a gap in an older experiment): the data manager adds a row to [`metadata/known_warnings.csv`](../metadata/known_warnings.csv) with the file, a piece of the warning's text, the reason, their initials and the date (YYYYMMDD). From then on that warning isn't shown or counted; the comment just notes how many known warnings were left out. Errors can't be accepted this way: they must be fixed. When the problem is fixed later, the validator's report lists the row as no longer needed.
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
| `No node metadata file` / `No row in metadata/nodes/<NODE>.csv is in force for plates started …` | Add your node file, or a row whose `valid_from` is on or before that date ([section 2](#2-check-your-nodes-setup-file)) |
| WARNING `Your node file's row for these plates … has no …` | Bring your node file up to date ([section 2](#2-check-your-nodes-setup-file)) |
| `Experiment is not registered` | Add it to `metadata/experiments.csv` ([section 5](#5-upload-pick-your-way)) |
| `Experiment folder needs a README.md` | Add `README.md` next to `raw/` |
| `raw/ has no subfolders` / `Only … belong in raw/` | Move the file directly into `raw/`; photos and PDFs go on Drive, or a few size photos in `size_photos/` next to `raw/` |
| `Date must be YYYYMMDD` (in `experiments.csv` or a node file) | Write the date as 8 digits, e.g. `20261111`. If Excel turned it into `11/11/26`, retype it as `20261111` |
| WARNING `Raw file deleted` | Your branch deletes a file that's on `main`. Fine if you meant it (git keeps the old copy); otherwise put it back |
| `Missing column` / `Unexpected column` in another table | Paste the template's header row back in ([Appendix A](#appendix-a-other-data-tables)) |

If the comment says **the pipeline tests failed**, the problem is in the code, not your data: post the link in Slack for the data manager.

## 7. Adding more later, and fixing mistakes

Files that are already merged can simply be corrected. **Git keeps every earlier version**, so nothing is lost: on GitHub, open a file and click **History** to see each change, who made it and when, and any earlier version.

- **Another day of the same experiment:** upload the new plate-reader files to the same `raw/` folder, with either an updated datasheet (add the new plates to it) or a second datasheet for just the new plates, named with the new date on the end: `datasheet_C1-VIMS-heatpriming_20261118.xlsx`. All of an experiment's datasheets are combined.
- **A mistake in a merged file:** on a new branch (e.g. `fix/C1-VIMS-heatpriming-sizes`), correct the file and upload it with the **same name** so it replaces the old one ([section 5e](#5e-fixing-files-on-your-branch)), then open a pull request. Say in the pull request what changed and why, and add a line to the experiment README's change log.
- **A bad plate-reader file** (wrong gain, read twice): rename it with `EXCLUDED` in the name, e.g. `…_P03_T1_EXCLUDED-read-twice.xlsx`, so it's kept but skipped. Or delete it if it's of no use; git keeps the old copy.

## 8. Names and IDs

You make **one code**: the experiment ID. Everything else is either your own label or made by the code.

| What | Write | Example |
|---|---|---|
| Experiment | `C1-<NODE>-<shortname>` (lowercase letters and numbers); check the [ID log](../metadata/ID_LOG.md#experiments) that it's free | `C1-VIMS-heatpriming` |
| Family | Your node's own label (or `C1-<NODE>-F###`) | `F12` |
| Oyster | Nothing: an oyster is its plate and well. A tagged oyster's tag goes in `tag_id` | |
| Plate | `P01`, `P02` … for each start date | `P03` |
| People | Initials | `ASH` |
| Plate reader, gear, site, oyster source | Once per node in [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) ([section 2](#2-check-your-nodes-setup-file)) | |
| Runs and plate IDs | Made by the code: `{NODE}-RZ-{YYYYMMDD}-{nn}` and `…-P{n}` (plates started the same day at the same temperature are one run) | `VIMS-RZ-20261111-01-P3` |
| Tissue sample | Pre-printed label `C1-<NODE>-S#####` | `C1-UW-S00412` |
| Branch / pull request | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` / `<EXPERIMENT_ID> <what> <date>` | `upload/C1-VIMS-heatpriming-20261111` |

Every code in use and the next free one for each node: [ID log](../metadata/ID_LOG.md). How each is built: [`metadata/id_scheme.csv`](../metadata/id_scheme.csv). Never reuse an ID.

## 9. Quick reference

| | |
|---|---|
| Before the run | [SOP](sop/resazurin_SOP.md) · [assay preparation](assay_preparation.md) checklist · print the [field sheet](resazurin_field_sheet.pdf) · [node file](#2-check-your-nodes-setup-file) up to date |
| Where files go | `data/<NODE>/<EXPERIMENT_ID>/raw/` (no subfolders) |
| Plate-reader files | `<start date>_<Site>_<Stage>_<Temp>_P<##>_T<hours>.xlsx` |
| Everything else | `datasheet_<EXPERIMENT_ID>.xlsx` ([template](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/templates/datasheet_TEMPLATE.xlsx)) |
| Photos, outlines, scans | Drive: `Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/` (optional: a few size photos in `data/<NODE>/<EXPERIMENT_ID>/size_photos/`) |
| Branch | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` |
| How to upload | [Website](#5a-github-website) · [GitHub Desktop](#5b-github-desktop) · [Terminal](#5c-terminal) |
| Problems | The robot's comment in the pull request's **Conversation** tab |
| No SOP deviations | `none` |
| QC flags | `1` pass · `2` not checked · `3` suspect · `4` fail · `9` missing (3 and 4 need a reason) |
| Correction after merge | Fix the file and upload it with the same name, on a new branch; git keeps the old version |
| Help | Project Slack channel, with your pull request link |

---

## Appendix A. Other data tables

Tissue samples, physiology and sizes measured without a resazurin run are uploaded as standard tables in the same `raw/` folder.

- Start from the table's template in [`docs/templates/`](templates/) (e.g. [`samples_TEMPLATE.csv`](templates/samples_TEMPLATE.csv)); keep its columns exactly.
- Name it `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v1.csv` (date = day collected), e.g. `samples_C1-UW-heatpriming_20271021_v1.csv`.
- Leave a cell empty, or write `NA`, for anything not measured (both mean the same); dates `YYYY-MM-DD`; numbers without units; values from [`vocab.csv`](../metadata/vocab.csv) copied exactly (`CTRL`, not `control`); `qc_flag` 3 or 4 with a reason in `notes`.
- Save as **CSV UTF-8** (Excel: **File → Save As → CSV UTF-8**). Format date and ID columns as **Text** before typing. Check it in a text editor: one header line, one line per record.

## Appendix B. The older upload format

Uploads before December 2026 used separate CSV sheets instead of the datasheet. They are still read, and you may still use them: `run_sheet_<EXP>.csv` or `runs_<EXP>.csv` (Runs), `plate_metadata_<EXP>.csv` or `wells_<EXP>.csv` (Wells; run details may also be columns here), `sizes_<EXP>.csv` (Sizes; `shell_length_mm` is accepted when no area was measured), `temperature_<EXP>.csv` (Temperatures) and `survival_<EXP>.csv` (Survival), with the same columns as the datasheet's tabs ([CSV templates](templates/)). Plate-reader files named `<YYYYMMDD>_plate<n>_T<hours>.txt` work too.

## Appendix C. GitHub words

| Word | Means |
|---|---|
| Repository (repo) | The project folder on GitHub, with its full history |
| `main` | The official, reviewed copy |
| Branch | Your own working copy |
| Commit | Saving a set of changes with a short note |
| Pull request | A request to add your branch to `main`; the checks and review happen there |
| Check | An automatic test on every pull request (✓ / ✗); *Validate data* also comments with what it found |
| Merge | Accepting a pull request |
