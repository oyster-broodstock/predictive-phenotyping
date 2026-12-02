# Upload guide, step by step

Every click needed to add data to the repository, for someone who has never used GitHub. Each step has two versions: **🌐 Website** (nothing to install) and **🖥 GitHub Desktop** (the app). Follow only the one you chose. If you haven't chosen, use the website.

[← Back to the main page](../README.md) · First time? Read [GitHub in plain English](github_basics.md) · Names and metadata: [Naming and metadata guide](naming_and_metadata.md)

**Contents**

- [Before you start](#before-you-start)
- [Step 1: Prepare your files](#step-1-prepare-your-files)
- [Step 2: Get the latest version (GitHub Desktop only)](#step-2-get-the-latest-version-github-desktop-only)
- [Step 3: Upload your files to a new branch](#step-3-upload-your-files-to-a-new-branch)
- [Step 4: New experiment? Add its metadata](#step-4-new-experiment-add-its-metadata)
- [Step 5: Open the pull request](#step-5-open-the-pull-request)
- [Step 6: Read the automatic check](#step-6-read-the-automatic-check)
- [Step 7: Read your data report](#step-7-read-your-data-report)
- [Step 8: Fix anything the reviewer asks for](#step-8-fix-anything-the-reviewer-asks-for)
- [Step 9: After merging](#step-9-after-merging)
- [Resazurin runs](#resazurin-runs)
- [Fixing data that are already merged](#fixing-data-that-are-already-merged)
- [Quick reference card](#quick-reference-card)

---

## Before you start

- [ ] You have a GitHub account and have **accepted the invitation** to `oyster-broodstock/predictive-phenotyping`. ([How](github_basics.md#one-time-setup))
- [ ] You know your **operator ID** (e.g. `UW-OP04`).
- [ ] You know the **experiment ID** (e.g. `C1-UW-heatpriming`). If the experiment is new, see [Step 4](#step-4-new-experiment-add-its-metadata).
- [ ] 🖥 Desktop only: GitHub Desktop is installed and the repo is cloned. ([How](github_basics.md#only-if-youll-use-github-desktop))

---

## Step 1: Prepare your files

Do this on your own computer, before touching GitHub.

**1a. Make a folder named with the date** the data were collected, as `YYYYMMDD` (e.g. `20271021`). Everything from that day goes inside it.

**1b. Fill in each table from its template** in [`docs/templates/`](templates/). To download one: open it on GitHub and click the **Download raw file** button (↓) at the top right of the file.

**1c. Name each table** `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v1.csv`, using the same date as the folder:

```
20271021/
├── measurements_C1-UW-heatpriming_20271021_v1.csv
├── plate-A-T0.txt  plate-A-T1.txt  …            ← plate-reader exports (resazurin only)
└── resazurin_layout_C1-UW-heatpriming_20271021.csv
```

**1d. Check every table** against this list:

- [ ] Saved as **CSV UTF-8** (Excel: **File → Save As → CSV UTF-8**), not `.xlsx`. [Excel tips](naming_and_metadata.md#8-working-in-excel-without-breaking-things)
- [ ] Header row exactly as in the template, with no columns added, removed, renamed or moved
- [ ] `NA` in every empty cell; no blank cells and no blank rows
- [ ] Dates as `YYYY-MM-DD`
- [ ] Categorical values copied from [`metadata/vocab.csv`](../metadata/vocab.csv)
- [ ] Operator IDs, not names
- [ ] Every `qc_flag` of `3` or `4` has a reason in `notes`
- [ ] For resazurin: see [Resazurin runs](#resazurin-runs) for what else is needed

**1e. Photos, notebook scans and PDFs go on Drive**, in `Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`, not on GitHub. Copy that Drive folder's link for your pull request.

---

## Step 2: Get the latest version (GitHub Desktop only)

🌐 **Website:** skip this step. The website always shows the latest version.

🖥 **GitHub Desktop:**

1. Open GitHub Desktop. Check that **Current Repository** (top left) says `predictive-phenotyping`.
2. Click **Current Branch** (top middle) and choose **main**.
3. Click **Fetch origin** (top right). If the button changes to **Pull origin**, click it.
4. Click **Current Branch → New Branch**. Name it `upload/<EXPERIMENT_ID>-<YYYYMMDD>` (e.g. `upload/C1-UW-heatpriming-20271021`) and click **Create Branch**.
5. Click **Publish branch** (top right).

You're now working on your own branch. The top middle shows its name.

---

## Step 3: Upload your files to a new branch

### 🌐 Website

1. Go to `https://github.com/oyster-broodstock/predictive-phenotyping`.
2. Click the **`data`** folder, then your **node** (e.g. `UW`).
3. **If your experiment folder already exists:** click it, then click **`raw`**.
   **If it's a new experiment:** stay in the node folder. On your computer, put your date folder inside a folder named after the experiment, with `raw` in between: `C1-UW-heatpriming/raw/20271021/…`. Also put the experiment's `README.md` in `C1-UW-heatpriming/` (see [Step 4](#step-4-new-experiment-add-its-metadata)).
4. Click **Add file** (top right) → **Upload files**.
5. **Drag your whole date folder** (or, for a new experiment, the whole experiment folder) from Finder or File Explorer onto the page. GitHub keeps the folders. Wait until every file is listed.
   - Check the paths shown. They must look like `data/UW/C1-UW-heatpriming/raw/20271021/measurements_…csv`.
   - The website takes at most **100 files per upload**. With more, upload the folder in two batches (the second time, see "Adding more files" below).
6. Scroll down to **Commit changes**:
   - In the first box, write a short description: `Add C1-UW-heatpriming 2027-10-21`.
   - Choose **"Create a new branch for this commit and start a pull request"**.
   - Name the branch `upload/C1-UW-heatpriming-20271021`.
7. Click **Propose changes**. GitHub opens the pull request form. Continue at [Step 5](#step-5-open-the-pull-request).

**Adding more files to the same upload later:** first switch to your branch. On the repo's front page, click the **branch menu** (it says `main`) and choose `upload/…`. Then go to the folder, choose **Add file → Upload files**, and this time pick **"Commit directly to the `upload/…` branch"**.

### 🖥 GitHub Desktop

1. In GitHub Desktop, click **Repository → Show in Finder** (Mac) or **Show in Explorer** (Windows). This opens the repo folder on your computer.
2. Go into `data`, then your node (e.g. `UW`).
3. **Existing experiment:** open it, open `raw`, and copy your date folder in.
   **New experiment:** make a folder named with the experiment ID, a `raw` folder inside it, and copy your date folder into `raw`. Add the experiment `README.md` (see [Step 4](#step-4-new-experiment-add-its-metadata)).
4. Back in GitHub Desktop, your files are listed under **Changes** on the left. Check that each path is `data/<NODE>/<EXPERIMENT_ID>/raw/<YYYYMMDD>/…`. Untick anything you didn't mean to add.
5. Bottom left: type a summary (`Add C1-UW-heatpriming 2027-10-21`) and click **Commit to upload/C1-UW-heatpriming-20271021**.
6. Click **Push origin** (top right).

---

## Step 4: New experiment? Add its metadata

Skip this step if the experiment already exists in [`metadata/experiments.csv`](../metadata/experiments.csv).

Otherwise, add these **on the same branch** (full details in the [naming and metadata guide](naming_and_metadata.md#5-starting-a-new-experiment)):

1. **A row in `metadata/experiments.csv`**
   - 🌐 Website: switch to your branch (branch menu → `upload/…`). Open `metadata/experiments.csv` and click the **pencil ✎** (Edit). Copy the last line, paste it on a new line, and change the values. Click **Commit changes…** → **Commit directly to the `upload/…` branch**.
   - 🖥 Desktop: open `metadata/experiments.csv` in a text editor (not Excel), add the line, save, then commit and push as in Step 3.
2. **The experiment README:** `data/<NODE>/<EXPERIMENT_ID>/README.md`, copied from [`docs/templates/experiment_README.md`](templates/experiment_README.md) and filled in.
3. **Any new gear units** in `metadata/units.csv`. Ask the data manager to add new operator or instrument IDs.
4. *(Optional)* A **design file**, `design_<EXPERIMENT_ID>.csv`, if your animals are in groups the data report should compare. [How](naming_and_metadata.md#groups-optional-design-file)

---

## Step 5: Open the pull request

🌐 **Website:** after Step 3 the form is already open. If you closed it, go to the repo's front page and click the yellow **Compare & pull request** banner (or **Pull requests → New pull request**, with base `main` and compare `upload/…`).

🖥 **Desktop:** click **Create Pull Request** (or **Branch → Create Pull Request**). Your browser opens the form.

Then:

1. **Title:** `<EXPERIMENT_ID> <what> <date>`, e.g. `C1-UW-heatpriming resazurin run 2027-10-21`.
2. **Description:** a checklist is already filled in. Answer each section, write `none` under SOP deviations if there were none, and paste the Drive link. For resazurin runs without R, add the [run details](#without-r).
3. Tick the checklist boxes that are true.
4. Click **Create pull request**.
5. **Post the pull request's link in the project Slack channel** so the data manager knows.

---

## Step 6: Read the automatic check

Within a few minutes, a check called **Validate data** appears near the bottom of your pull request.

- **Green ✓**: every file meets the standards. Wait for the review.
- **Yellow ●**: still running. Wait a minute and refresh.
- **Red ✗**: click **Details**. The summary lists each problem, with its file, row and column. Fix them as in [Step 8](#step-8-fix-anything-the-reviewer-asks-for).

**What the common messages mean:**

| The check says | It means | Fix |
|---|---|---|
| `Blank cell - write NA …` | Empty cells | Type `NA` in them |
| `Not in controlled vocabulary '…'` | A value isn't on the allowed list | Copy the right value from [`vocab.csv`](../metadata/vocab.csv) (capitals matter) |
| `Missing column(s)` / `Unexpected column(s)` / `out of dictionary order` | The header doesn't match the template | Paste the template's header row back in |
| `File name must be {table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv` | The name is wrong | Rename the file and upload it again |
| `Raw files go in a dated folder` | A file sits directly in `raw/` | Put it in `raw/<YYYYMMDD>/` |
| `Date in file name (…) doesn't match its folder` | File date ≠ folder date | Rename the file (or the folder) so they match |
| `Value not found in … - add it to metadata/… first` | An ID (unit, operator, instrument) isn't registered | Add it to that registry, or ask the data manager |
| `Experiment is not registered` | No row in `experiments.csv` | Do [Step 4](#step-4-new-experiment-add-its-metadata) |
| `Experiment folder needs a README.md` | README missing | Add it from the template |
| `Required value is NA` | A required column is `NA` | Fill it in. If it's truly unknown, set that row's `qc_flag` to `9` and say why in `notes` |
| `qc_flag 3/4 needs an explanation in notes` | A flagged row has no reason | Write the reason in `notes` |
| `Date must be YYYY-MM-DD` | Excel changed a date | Fix the date ([Excel tips](naming_and_metadata.md#8-working-in-excel-without-breaking-things)) |
| `Committed raw file was modified` | You edited an already-merged file | Undo the edit and add a `_v2` instead ([how](#fixing-data-that-are-already-merged)) |

Messages marked **WARNING** don't block your upload, but read them.

---

## Step 7: Read your data report

When you upload raw data, a second process, **Experiment reports**, adds a commit to your pull request a few minutes later. That commit contains:

- `outputs/data_reports/<NODE>/<EXPERIMENT_ID>/data_report_<EXPERIMENT_ID>_<YYYYMMDD>.md`: your experiment's summary, with figures
- `outputs/analysis/<NODE>/<EXPERIMENT_ID>/`: the tables and figures behind it

To read it: in your pull request, open the **Files changed** tab, find the `data_report_….md` file, click **⋯** → **View file**.

**Check that:**

- [ ] The number of runs, plates and animals is right
- [ ] The raw-fluorescence figure looks sensible (blanks flat, samples rising)
- [ ] The groups (temperature, treatment, design-file groups) are the ones you expect
- [ ] The QC section lists only problems you know about

🖥 **Desktop users:** because the robot added a commit to your branch, click **Fetch origin → Pull origin** before you change anything else.

---

## Step 8: Fix anything the reviewer asks for

The data manager may comment on your pull request (you'll get an email). Until it's merged, you can freely replace **your own new files**.

🌐 **Website:**

1. Fix the file on your computer. **Keep the same file name.**
2. On the repo's front page, switch the **branch menu** to your `upload/…` branch.
3. Go to the file's folder → **Add file → Upload files** → drag in the fixed file.
4. Choose **Commit directly to the `upload/…` branch** → **Commit changes**.

🖥 **Desktop:**

1. **Fetch origin → Pull origin** first.
2. Fix the file in the repo folder and save.
3. Commit (with a summary like `Fix blank cells in measurements`) → **Push origin**.

The pull request updates by itself and the check runs again. Reply to the comment (e.g. "Fixed"), and post in Slack if it's urgent.

---

## Step 9: After merging

When the check is green and the reviewer approves, they click **Merge**. Your data are now in `main`, and the branch is deleted automatically.

🖥 **Desktop clean-up:** switch **Current Branch** to **main** → **Fetch origin → Pull origin**. If your old branch is still listed, delete it with **Branch → Delete…**. Start your next upload from Step 2 with a **new** branch.

---

## Resazurin runs

A resazurin day needs, in its date folder:

1. **The plate-reader exports:** one file per plate per timepoint, named so the plate and hour are at the end (`plate-C-T0.txt`, `plate-C-T1.5.txt`, `DemoPlate3T2.xlsx`). `.txt`, `.csv` and `.xlsx` are fine. Gen5 `.xpt` files must be exported as text first.
2. **The plate layout:** which oyster is in which well. [Columns explained](naming_and_metadata.md#the-plate-layout-which-oyster-is-in-which-well).
3. **The run tables:** `resazurin_reads_…` and `resazurin_runs_…`. These are written for you, as below.

### With R

1. In GitHub Desktop, do [Step 2](#step-2-get-the-latest-version-github-desktop-only) and copy the date folder (exports + layout) into `data/<NODE>/<EXPERIMENT_ID>/raw/`.
2. Open `code/resazurin/ingest.Rmd` in RStudio → arrow next to **Knit** → **Knit with Parameters…**.
3. Fill in the form: `exports` = the date folder (e.g. `data/UW/C1-UW-heatpriming/raw/20271021`), `layout` = your layout file, the experiment ID, the run ID, time zone, operator, instrument, reagent details and SOP deviations.
4. Click **Knit**. It writes `resazurin_reads_…` and `resazurin_runs_…` into the date folder, and the report shows a plot of every plate so you can check it.
5. Several runs on one day: knit once per run, each with its own layout. They're added to the same two files.
6. Commit and push as in [Step 3](#step-3-upload-your-files-to-a-new-branch) (the GitHub Desktop part), then continue at [Step 5](#step-5-open-the-pull-request).

### Without R

Upload the date folder with the exports and the layout as in [Step 3](#step-3-upload-your-files-to-a-new-branch). In your pull request description, paste this block filled in. The data manager will create the run tables on your branch.

```
Run details (one block per run)
run_id:                 UW-RZ-20271021-01
plates in this run:     A, B, C   (as in the export file names)
layout file:            resazurin_layout_C1-UW-heatpriming_20271021.csv
time zone:              America/Los_Angeles
operator_id:            UW-OP04
instrument_id:          UW-PR01
protocol version:       1.0.0
resazurin lot:          R-27-001A
resazurin µg/mL:        111
antibiotic:             none
incubation temp (°C):   20
volume per well (µL):   1000
gain (if not in file):  NA
SOP deviations:         none
```

---

## Fixing data that are already merged

Merged raw data are **never edited**, so there is always a record of what was submitted. To correct a file:

1. Make a **complete** corrected copy (all rows, not just the changed ones).
2. Give it the same name with the next version number: `…_20271021_v1.csv` → `…_20271021_v2.csv`.
3. Put it in the **same date folder**, next to v1, on a new branch (e.g. `fix/C1-UW-heatpriming-measurements`).
4. Open a pull request saying what changed and why, and add a line to the experiment README's **Change log**.

The code always uses the highest version, and v1 stays as the record.

---

## Quick reference card

| | |
|---|---|
| Repo | `github.com/oyster-broodstock/predictive-phenotyping` |
| Where files go | `data/<NODE>/<EXPERIMENT_ID>/raw/<YYYYMMDD>/` |
| File name | `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v1.csv` (date = folder date) |
| Branch | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` |
| Pull request title | `<EXPERIMENT_ID> <what> <date>` |
| Empty cell | `NA` |
| Dates | `YYYY-MM-DD` |
| QC flags | 1 pass · 2 not checked · 3 suspect · 4 fail · 9 missing |
| No SOP deviations | `none` |
| Correction after merge | new `_v2` file, never edit v1 |
| Desktop routine | Pull before you start · Commit · Push when done |
| Help | Project Slack channel, with your pull request link |

### Checking files yourself before uploading (optional, needs R)

With the repo cloned in GitHub Desktop and your files copied in, open `code/validate.Rmd` in RStudio and click **Knit**. It runs the same checks as the pull request and lists every problem, with its file, row and column.
