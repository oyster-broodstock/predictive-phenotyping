# Upload guide

Everything you need to add data to the repository, in one place: how GitHub works, a to-do list for each resazurin experiment, every click for uploading, and how to name things. You don't need to know Git, R or anything else.

[← Back to the main page](../README.md) · Codes in use and the next free ones: [ID log](../metadata/ID_LOG.md)

**Contents**

1. [GitHub in plain English](#1-github-in-plain-english) (read once, 10 minutes)
2. [Resazurin experiment to-do list](#2-resazurin-experiment-to-do-list) (the files to make)
3. [Other data tables](#3-other-data-tables) (samples, physiology, sizes without a resazurin run)
4. [Uploading, step by step](#4-uploading-step-by-step) (website or GitHub Desktop)
5. [Reading the automatic check](#5-reading-the-automatic-check)
6. [Adding more later, and fixing mistakes](#6-adding-more-later-and-fixing-mistakes)
7. [Names and IDs](#7-names-and-ids)
8. [When things go wrong](#8-when-things-go-wrong)
9. [Quick reference card](#9-quick-reference-card)

---

## 1. GitHub in plain English

### The idea

The repository ("repo") is a shared folder that remembers every change ever made to it. Nobody edits the official copy directly. Instead, you make your own working copy (a **branch**), put your files there, and ask for them to be added (a **pull request**). A robot checks your files, a person reviews them, and only then are they **merged** into the official copy (**`main`**). Nothing you do on your branch can break anyone else's data, so you can't make a mistake that can't be fixed. It works like suggesting changes on a shared Google Doc.

| Word | What it means | Everyday comparison |
|---|---|---|
| **Repository (repo)** | The project folder on GitHub, with its full history | A shared Drive folder that keeps every version |
| **`main`** | The official, reviewed copy of the data | The approved version of a document |
| **Branch** | Your own working copy of the repo, under a name you choose | A draft only you are editing |
| **Commit** | Saving a set of changes, with a short note saying what you did | Clicking *Save* and writing what changed |
| **Push** / **Pull** | Sending your saved changes up to GitHub / bringing GitHub's changes down to your computer (GitHub Desktop only) | Uploading / downloading |
| **Pull request (PR)** | A request to add your branch to `main`, where checks and review happen | "Please review my suggested changes" |
| **Check** | An automatic test on every pull request (green ✓ or red ✗) | A spell-checker for data |
| **Merge** | Accepting a pull request; your changes join `main` | Accepting the suggestions |
| **Clone** | A full copy of the repo on your computer (GitHub Desktop only) | Syncing a Drive folder to your laptop |

### Two ways to work: pick one

| | 🌐 **GitHub website** | 🖥 **GitHub Desktop** |
|---|---|---|
| Install anything? | No | Yes, a free app |
| Best for | Occasional uploads; anyone new to GitHub | Frequent uploads; people who also use R on the data |
| Push / pull? | Not needed: every upload goes straight to GitHub | Yes (two buttons) |
| Can run the R notebooks? | No | Yes, the repo is on your computer |

**Not sure? Use the website.** Every step below has both versions; follow only yours.

### One-time setup

1. **Make a GitHub account** at [github.com/signup](https://github.com/signup), with your university email.
2. **Send your username to the lead data manager** to be added to `oyster-broodstock/predictive-phenotyping`. Accept the email invitation.
3. **Use your initials** (e.g. `ASH`) wherever a sheet asks who did something. Nothing needs registering: there are no person codes.
4. **Bookmark the repo:** `https://github.com/oyster-broodstock/predictive-phenotyping`.
5. 🖥 **Desktop only:** install [GitHub Desktop](https://desktop.github.com) and sign in (**GitHub Desktop → Settings → Accounts**; Windows: **File → Options → Accounts**). Then **File → Clone repository… → GitHub.com** tab → `oyster-broodstock/predictive-phenotyping` → **Clone**. It lands in `Documents/GitHub/predictive-phenotyping`, a normal folder you can open in Finder or File Explorer.

### The golden rules

1. **Never work on `main`.** Always make a branch first. (`main` is locked, so GitHub refuses anyway.)
2. **One upload = one branch = one pull request.**
3. 🖥 **Pull before you start, push when you finish.**
4. **Never edit data that are already merged.** Corrections are a new version next to the old file ([section 6](#6-adding-more-later-and-fixing-mistakes)).
5. **When something looks wrong, stop and ask** in Slack. Nothing on your branch can damage `main`.

---

## 2. Resazurin experiment to-do list

Tick each box as you go. You upload **four kinds of files**, all in one folder; the code builds the run and read tables, the analysis, a temperature check and the data report from them.

```
data/<NODE>/<EXPERIMENT_ID>/raw/
├── 20271021_plate1_T0.txt        ← A. plate-reader files: one per plate per timepoint
├── 20271021_plate1_T1.txt
├── 20271021_plate1_T24.txt       ←    read the next morning: still the start date in the name
├── 20271104_plate1_T0.txt        ←    another day of the same experiment (labels may repeat on another date)
├── …
├── plate_metadata_<EXPERIMENT_ID>.csv   ← B. what is in every well
├── sizes_<EXPERIMENT_ID>.csv            ← C. the size of every oyster
└── temperature_<EXPERIMENT_ID>.csv      ← D. well temperatures at each timepoint
```

### 2.1 Before the experiment

- [ ] **Choose the experiment ID:** `C{cycle}-{NODE}-{shortname}`, e.g. `C1-UW-heatpriming`. Shortname: lowercase letters and numbers only. Check it isn't taken in the [ID log](../metadata/ID_LOG.md#experiments).
  - One experiment = one ID = one folder, however many days it runs. A different experiment (different question or different oysters) gets a new ID and its own folder.
- [ ] **Check your node's metadata file**, [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) (e.g. [`UW.csv`](../metadata/nodes/UW.csv)). It describes your node's setup once, so the plate sheet doesn't have to repeat it on every row: the **plate reader** (make and model, serial, gain), the usual **operator** (initials), and the **gear, site and oyster source**. If something has changed (a new plate reader, oysters from a new source), **add a row** to it in your upload's pull request, as in [section 4, step 3](#step-3-new-experiment-register-it-same-branch).
- [ ] **No ID for each oyster is needed.** Every oyster is identified by its plate and well. Just know which **family** (and treatment) each oyster belongs to. Optional: a bag or tray label can go in a `unit_id` column (any text, nothing to register), and a tagged oyster's tag in `animal_id`.
- [ ] **Download the three templates** (open each, then click **Download raw file** ↓): [`plate_metadata_TEMPLATE.csv`](templates/plate_metadata_TEMPLATE.csv), [`sizes_TEMPLATE.csv`](templates/sizes_TEMPLATE.csv) and [`temperature_TEMPLATE.csv`](templates/temperature_TEMPLATE.csv).
- [ ] **Have a thermometer or probe ready** to measure the temperature in 3-5 wells of every plate at every read.
- [ ] **Make a folder named `raw`** on your computer. Everything for this experiment goes in it, with no folders inside.

### 2.2 A. Plate-reader files (each plate-reading day)

- [ ] **Export one file per plate per timepoint**, as text (`.txt`), `.csv` or `.xlsx` (`.tsv` and `.xls` work too). Gen5 users: export as text, not `.xpt`.
- [ ] **Rename each file** and save it in `raw`:

  ```
  <YYYYMMDD>_plate<n>_T<hours>.txt
  ```

  | Part | What to write | Example |
  |---|---|---|
  | `YYYYMMDD` | The day the plate was **started** (its T0 read) | `20271021` |
  | `plate<n>` | The word `plate` + the plate's number or letter | `plate1`, `plateB` |
  | `T<hours>` | Hours since T0, at the very end. Decimals are fine | `T0`, `T1`, `T1.5`, `T24` |

- [ ] **Keep the start date on every file of a plate**, even a next-day read: a T24 read on 22 October of a plate started on 21 October is `20271021_plate1_T24.txt`.
- [ ] **Different labels for plates started the same day** (`plate1`, `plate2` …, or `plate21C` / `plate36C`). On another day you can start again at `plate1`.
- [ ] **Every plate has a `T0` file.** A missing later timepoint is fine; the curve uses the timepoints that are there. If your protocol's first read is not at 0 h, name the files by their real hours (`T0.5`, `T1.5` …): the first read is then used as the baseline, and the check reminds you with a warning.
- [ ] **A bad file** (wrong gain, wrong plate, read twice): don't delete it. Add `EXCLUDED` and a reason to the end of the name, e.g. `20271021_plate3_T0_EXCLUDED-read-twice.txt`. It's kept as a record and skipped.
- Optional: an extra identifier may go between the date and the plate, e.g. `20271021_36C_plate2_T3.txt`. The date stays first and `T<hours>` last; the temperature still goes in the metadata sheet.

### 2.3 B. Plate metadata sheet

One sheet for the whole experiment: **one row for every used well**, on every plate, on every day. Empty wells are left out.

- [ ] **Open the template** in Excel or Google Sheets and delete its example rows (keep the header).
- [ ] **One row per used well:**

  | Column | What to write | Example |
  |---|---|---|
  | `date` | The plate's start date, `YYYYMMDD`, as in its file names | `20271021` |
  | `plate` | The plate label from its file names | `plate1` (or `1`, or `Plate 1`) |
  | `well` | The well | `A1` (or `A01`) |
  | `well_type` | `sample` (an oyster), `blank` or `standard` | `sample` |
  | `family_id` | The oyster's family (any label your node uses); empty for blanks | `C1-UW-F035` or `35` |
  | `unit_id` | Optional: the bag or tray label, any text; empty for blanks | `bag 3` |
  | `animal_id` | Only if the oyster has its own tag | `C1-UW-F012-T0031` |
  | `temperature_c` | Incubation temperature of the plate, °C, number only | `36` |
  | `exclude`, `exclude_reason` | `TRUE` and why, for a bad well (gaping, dead, spilled); otherwise empty | `TRUE`, `gaping before T0` |
  | `notes` | Anything else about the well | |

- [ ] **Add a column for each treatment to compare**, with any name: `treatment`, `line`, `tank`, `tumbled` … The data report compares the groups in these columns, and the families in `family_id`.
- [ ] **Fill in the run details** on every row (copy each value down):

  | Column | What to write | Example |
  |---|---|---|
  | `reagent_lot` | Resazurin lot | `R-27-001A` |
  | `resazurin_ug_ml` | Resazurin concentration (µg/mL) | `111` |
  | `antibiotic` | Antibiotic in the solution, or `none` | `none` |
  | `volume_ul` | Volume per well (µL) | `1000` |
  | `protocol_version` | SOP version | `1.0.0` |
  | `sop_deviations` | Every departure from the SOP, or `none` | `incubated 4 h instead of 6 h` |
  | `run_qc_flag`, `run_notes` | Optional: `3` (suspect) or `4` (failed) for the whole run, with the reason | `3`, `incubator drifted to 21.4 C` |

  Values may differ between plates (e.g. a new reagent lot on day 2) but must be the same for every well of one plate. Unknown? Leave it empty: the run is flagged `9` (missing information) and the report lists what's missing.

  **Not in this sheet:** the plate reader, gain, operator, gear, site and oyster source. They come from your node's file, [`metadata/nodes/<NODE>.csv`](../metadata/nodes/), using its row in force on each plate's start date. If one plate differs (a borrowed plate reader, someone else ran it), add a column with the node file's name for it (`operator`, `plate_reader`, `plate_reader_serial`, `gain`, `gear_type`, `site` or `oyster_source`) and fill it in for that plate: the sheet's value wins.
- [ ] **Save it** as `plate_metadata_<EXPERIMENT_ID>.csv` (or `.xlsx`, first sheet only) in `raw`.

Plates started the same day **at the same temperature** become one run (IDs like `UW-RZ-20271021-01`, made by the code). Empty cells are fine in this sheet, and column names are matched loosely (`Temperature` works for `temperature_c`), but copying the template's header is safest.

> **Excel tip:** Excel turns `20271021` into a date and `01` into `1`. Format the `date` and `plate` columns as **Text** before typing, and check them before saving.

### 2.4 C. Size sheet

One sheet for the whole experiment: **one row for every oyster** (every `sample` well). Blanks need no row.

- [ ] **Open the template** and delete its example rows.
- [ ] **One row per oyster:**

  | Column | What to write | Example |
  |---|---|---|
  | `date`, `plate`, `well` | Exactly as in the plate metadata sheet, so each size finds its oyster | `20271021`, `plate1`, `A2` |
  | `shell_length_mm` | Shell length in mm, **number only** (no "mm") | `8.4` |
  | `shell_width_mm`, `shell_depth_mm`, `total_weight_g` | If measured; otherwise empty | `6.1` |
  | `qc_flag`, `notes` | Optional: `3`/`4` for a doubtful size, with the reason | `shell chipped` |

- [ ] **Save it** as `sizes_<EXPERIMENT_ID>.csv` (or `.xlsx`) in `raw`.

Results are divided by shell length. An oyster without a size is still analysed, but not size-adjusted (the report warns you).

### 2.5 D. Temperature log

One log for the whole experiment: at **every timepoint**, measure the temperature **in 3-5 wells of every plate** (right after the plate is read), and write **one row per reading**. The data report plots these over time against each plate's target, so you can see that every treatment stayed at its temperature.

- [ ] **Open the template** and delete its example rows.
- [ ] **One row per temperature reading:**

  | Column | What to write | Example |
  |---|---|---|
  | `experiment_id` | The experiment ID | `C1-UW-heatpriming` |
  | `date` | The plate's start date, `YYYYMMDD`, as in its file names | `20271021` |
  | `plate` | The plate label, as in its file names | `plate1` |
  | `timepoint_h` | Hours since T0, as in the file name's `T<hours>` (`T1.5` → `1.5`) | `0`, `1`, `24` |
  | `well` | The well the reading was taken in | `C5` |
  | `temperature_c` | The temperature, °C, number only | `36.2` |
  | `read_time`, `instrument_id`, `operator_id`, `notes` | Optional: clock time, thermometer, initials of who measured, anything else | `10:01`, `probe 2`, `ASH` |

- [ ] **Save it** as `temperature_<EXPERIMENT_ID>.csv` (or `.xlsx`) in `raw`.

The check warns you (it doesn't block the upload) when a plate has fewer than 3 readings at a timepoint, or when a plate's average at a timepoint is more than **2 °C** from the `temperature_c` target in the metadata sheet. Explain any real excursion in `sop_deviations` or `run_notes`.

### 2.6 Final check

- [ ] Every file is directly in `raw`, with no folders inside it.
- [ ] Every plate-reader file name **starts with a date** and **ends with `_T<hours>`**.
- [ ] Every date + plate in the file names has rows in the metadata sheet, and every date + plate in the sheet has files.
- [ ] Every plate has a `T0` file.
- [ ] Every `sample` well has a `family_id` and a row in the size sheet.
- [ ] Your node's file, `metadata/nodes/<NODE>.csv`, has a row in force on every plate's start date, with the right plate reader, gear, site and oyster source.
- [ ] Every plate has 3-5 temperature readings at every timepoint in the temperature log.
- [ ] `sop_deviations` is filled in (`none` if the SOP was followed).
- [ ] No people's full names anywhere: use initials.
- [ ] Photos, notebook scans and PDFs are **not** in `raw`: they go in the experiment's Drive folder, `Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`.

Then upload, as in [section 4](#4-uploading-step-by-step).

---

## 3. Other data tables

Tissue samples, physiology assays, and shell sizes measured without a resazurin run are uploaded as standard tables in the same `raw/` folder.

- [ ] **Start from the table's template:** [`samples_TEMPLATE.csv`](templates/samples_TEMPLATE.csv), [`physiology_TEMPLATE.csv`](templates/physiology_TEMPLATE.csv), [`measurements_TEMPLATE.csv`](templates/measurements_TEMPLATE.csv), or any other in [`docs/templates/`](templates/).
- [ ] **Name it** `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv`:

  | Piece | Where it comes from | Example |
  |---|---|---|
  | `{table}` | The table name, as in [`metadata/tables.csv`](../metadata/tables.csv) (also the template's name) | `samples` |
  | `{EXPERIMENT_ID}` | Your experiment ID | `C1-UW-heatpriming` |
  | `{YYYYMMDD}` | The day the data were collected | `20271021` |
  | `v{n}` | `v1`; a correction after merging is `v2`, `v3` … | `v1` |

  e.g. `samples_C1-UW-heatpriming_20271021_v1.csv`, in `data/UW/C1-UW-heatpriming/raw/`.
- [ ] **Fill it in by these rules** (the check enforces them):

  | Rule | Why | Example |
  |---|---|---|
  | **Keep the template's columns.** Don't rename, reorder, add or delete any | The check compares the header with the [data dictionary](../metadata/data_dictionary.csv) | |
  | **Write `NA`** for anything not measured or not applicable. **No blank cells** | A blank could mean "forgot"; `NA` means "nothing here" | `NA` |
  | **Dates `YYYY-MM-DD`**; date-times with the UTC offset (sensors: UTC with `Z`) | One format, nodes in different time zones | `2027-10-21`, `2027-10-21T09:00:00-07:00` |
  | **Numbers only** in number columns: `.` for decimals, no units in cells (the unit is in the column name) | So they can be calculated | `shell_length_mm` = `37.1` |
  | **Categorical values copied from [`vocab.csv`](../metadata/vocab.csv)**, capitals included | `CTRL` and `control` would be two groups | `CTRL`, `mantle` |
  | **People are initials**, never full names | Privacy | `ASH` |
  | **`qc_flag`**: `1` pass, `2` not checked, `3` suspect, `4` fail, `9` missing. Flags `3` and `4` need the reason in `notes` | Bad data are flagged, never deleted | `shell cracked during handling` |
  | A **required** column may be `NA` only if that row's `qc_flag` is `4` or `9` | Missing information is marked as missing | |
  | **`sop_deviations`**: every departure from the SOP, or exactly `none` | Deviations are data | |
  | **No restricted information** (exact coordinates, storage locations, names) | The data are meant to be shared openly | |

- [ ] **Save as CSV UTF-8.** Excel: **File → Save As → CSV UTF-8 (Comma delimited)**; click **Keep current format** if asked. Excel changes data silently, so also:
  - format date and ID columns as **Text** *before* typing (Excel turns `2027-10-21` into `10/21/27`, `01` into `1` and `3-4` into a date);
  - don't open and re-save a CSV you didn't change;
  - don't use colours, comments or merged cells to carry information (put it in `notes` or `qc_flag`);
  - one table per file, with no summary rows, totals or blank lines at the top.
  - **Check:** open the CSV in TextEdit or Notepad. It should be one header line, then one comma-separated line per record, with `NA` where nothing was measured.

---

## 4. Uploading, step by step

### Step 1: Make your branch

🌐 **Website:** nothing to do yet; the branch is made when you upload in Step 2.

🖥 **Desktop:**

1. Open GitHub Desktop; check **Current Repository** (top left) says `predictive-phenotyping`.
2. **Current Branch** (top middle) → **main** → **Fetch origin** (top right). If it then says **Pull origin**, click it.
3. **Current Branch → New Branch**: name it `upload/<EXPERIMENT_ID>-<YYYYMMDD>` (e.g. `upload/C1-UW-heatpriming-20271021`) → **Create Branch** → **Publish branch**.

### Step 2: Upload your files

🌐 **Website:**

1. Go to the repo, click **`data`**, then your **node** (e.g. `UW`).
2. **Existing experiment:** click it, then **`raw`**. **New experiment:** stay in the node folder; on your computer, put your `raw` folder inside a folder named with the experiment ID (`C1-UW-heatpriming/raw/…`), with the experiment's `README.md` beside `raw` (see Step 3).
3. **Add file → Upload files**, and drag in your files (existing experiment) or the whole experiment folder (new experiment). GitHub keeps the folders. Wait until every file is listed.
   - Check the paths look like `data/UW/C1-UW-heatpriming/raw/20271021_plate1_T0.txt`.
   - At most **100 files per upload**; upload more in a second batch (see the last line of this step).
4. Under **Commit changes**: describe it (`Add C1-UW-heatpriming 2027-10-21`), choose **Create a new branch for this commit and start a pull request**, name the branch `upload/<EXPERIMENT_ID>-<YYYYMMDD>`, and click **Propose changes**. The pull request form opens (Step 4).

**Adding files to the same upload later:** switch the **branch menu** on the repo's front page to your `upload/…` branch, go to the folder, **Add file → Upload files**, and choose **Commit directly to the `upload/…` branch**.

🖥 **Desktop:**

1. **Repository → Show in Finder / Show in Explorer**, then open `data` → your node.
2. **Existing experiment:** open it, open `raw`, and copy your files in. **New experiment:** make a folder named with the experiment ID and copy your `raw` folder into it (plus the README, Step 3).
3. Back in GitHub Desktop, check each path under **Changes** is `data/<NODE>/<EXPERIMENT_ID>/raw/<file>`. Untick anything you didn't mean to add (e.g. `.DS_Store`, `~$…` lock files).
4. Bottom left: a summary (`Add C1-UW-heatpriming 2027-10-21`) → **Commit to upload/…** → **Push origin**.

### Step 3: New experiment? Register it (same branch)

Skip items 1 and 2 if the experiment is already in the [ID log](../metadata/ID_LOG.md#experiments). Otherwise add, **on your branch**:

1. **A row in [`metadata/experiments.csv`](../metadata/experiments.csv).** 🌐 Switch to your branch, open the file, click the **pencil ✎**, copy the last line onto a new line and change the values, then **Commit changes… → Commit directly to the `upload/…` branch**. 🖥 Edit it in a text editor, then commit and push. Put a value containing a comma in double quotes. **Never open `experiments.csv` or a node file in Excel**: saving turns every date in the file into `10/22/27` and the check fails.

   | Column | What to write | Example |
   |---|---|---|
   | `experiment_id` | The new ID | `C1-UW-heatpriming` |
   | `node` | Your node (`HUB` for cross-node work) | `UW` |
   | `cycle` | Production cycle | `C1` |
   | `title` | One plain-English line | `Heat-primed vs control seed, resazurin at 30 °C` |
   | `assays` | Tables expected, separated by `;` (resazurin: `resazurin_runs;resazurin_reads;measurements`) | `resazurin_runs;resazurin_reads;measurements` |
   | `start_date`, `end_date` | `YYYY-MM-DD`; `end_date` is `NA` while it's running | `2027-10-21`, `NA` |
   | `status` | `planned`, `in_progress` or `complete` | `in_progress` |
   | `contact_operator_id` | The main contact's initials | `ASH` |
   | `drive_folder` | Link to the Drive folder with photos and scans, or `NA` | `https://drive.google.com/…` |
   | `notes` | Anything else, or `NA` | `NA` |

2. **The experiment README:** copy [`templates/experiment_README.md`](templates/experiment_README.md) to `data/<NODE>/<EXPERIMENT_ID>/README.md` and fill in every section (purpose, oysters, design, deviations, data quality, change log, Drive link). Write for someone reading it in five years. Example: [`C1-VIMS-tumbledemo`](../data/VIMS/C1-VIMS-tumbledemo/README.md).
3. **Your node's setup, if it changed** (do this for any upload, new experiment or not). Open [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) the same way as `experiments.csv` (✎ editor or a text editor, never Excel). If the plate reader, usual operator, gear, site or oyster source is different from the last row, **add a new row** with the date the change started in `valid_from`. Don't edit the old row: it still describes the earlier runs. A node with no file yet copies [`templates/node_TEMPLATE.csv`](templates/node_TEMPLATE.csv) to `metadata/nodes/<NODE>.csv`.

   | Column | What to write | Example |
   |---|---|---|
   | `node` | Your node, as in the file name | `UW` |
   | `valid_from` | First day this setup was used, `YYYY-MM-DD` | `2027-10-01` |
   | `operator` | Initials of who usually runs the plates, or `NA` | `ASH` |
   | `plate_reader` | Make and model (**required**) | `Agilent BioTek Synergy HTX` |
   | `plate_reader_serial` | Serial number, or `NA` | `1234567` |
   | `gain` | Gain used, if the exports don't record it, or `NA` | `100` |
   | `gear_type` | What the oysters are held in | `bag`, `upweller`, `tray` |
   | `site` | Where the oysters are held | `PAC-NET` |
   | `oyster_source` | Hatchery, cohort or broodstock line | `UW hatchery 2027 cohort` |
   | `notes` | Anything else, or `NA` | `NA` |

   A run uses the row whose `valid_from` is the latest on or before the plate's start date.

### Step 4: Open the pull request

🌐 After Step 2 the form is open. If you closed it: the repo's front page → yellow **Compare & pull request** banner (or **Pull requests → New pull request**, base `main`, compare `upload/…`).
🖥 **Create Pull Request** (or **Branch → Create Pull Request**); the form opens in your browser.

1. **Title:** `<EXPERIMENT_ID> <what> <date>`, e.g. `C1-UW-heatpriming resazurin run 2027-10-21`.
2. **Description:** answer each section of the checklist that's already there, write `none` under SOP deviations if there were none, paste the Drive link, and tick the boxes that are true.
3. **Create pull request**, then **post its link in the project Slack channel**.

### Step 5: Wait for the checks and read your data report

- **Validate data** appears within a few minutes: green ✓ = all good; yellow ● = running; red ✗ = open the check's **Summary** page to see the list of problems ([section 5](#5-reading-the-automatic-check)).
- **Experiment reports** then adds a commit with your data report, `outputs/data_reports/<NODE>/<EXPERIMENT_ID>/data_report_<EXPERIMENT_ID>_<YYYYMMDD>.md`, plus the tables and figures in `outputs/analysis/<NODE>/<EXPERIMENT_ID>/` and an updated [ID log](../metadata/ID_LOG.md). To read it: **Files changed** tab → the `data_report_….md` file → **⋯ → View file**. Check that:
  - [ ] the numbers of runs, plates and oysters are right;
  - [ ] the raw-fluorescence figure looks sensible (blanks flat, samples rising);
  - [ ] the groups (temperature and your extra metadata columns) are the ones you expect;
  - [ ] the **incubation temperatures** figure shows every plate near its target;
  - [ ] the QC section lists only problems you know about.
- 🖥 Because the robot added a commit, click **Fetch origin → Pull origin** before changing anything else.

### Step 6: Fix anything the reviewer asks for

The data manager may comment (you'll get an email). Until it's merged, you can freely replace **your own new files**: fix the file, **keep the same name**, and

- 🌐 switch the branch menu to your `upload/…` branch, go to the folder, **Add file → Upload files**, **Commit directly to the `upload/…` branch**;
- 🖥 **Fetch origin → Pull origin**, fix the file in the repo folder, commit (`Fix blank cells in samples`), **Push origin**.

To remove a file from your branch: open it on GitHub → **⋯ → Delete file** → commit to your branch. The check reruns by itself. Reply to the comment ("Fixed").

### Step 7: After merging

The reviewer clicks **Merge**; your data are in `main` and the branch is deleted. 🖥 Switch to **main** → **Fetch origin → Pull origin**, delete the old branch (**Branch → Delete…**), and start your next upload with a **new** branch.

**Want to check before opening the pull request?** 🖥 With your files copied into the repo folder, open `pipeline/validate.Rmd` in RStudio and click **Knit**: it runs the same checks and lists every problem with file, row and column. `pipeline/resazurin/process.Rmd` builds the tables and plots every plate.

---

## 5. Reading the automatic check

When **Validate data** has a red ✗, there are three places to see what's wrong. Each one lists every problem with its file, row and column:

1. **The Summary page (easiest).** Click **Details** next to the red ✗, then click **Summary** at the top of the left sidebar. Scroll to the **Data validation: FAILED** table. Errors are also listed there as red annotations.
   - Not in a pull request (e.g. a check that failed on `main`)? Use the **Actions** tab at the top of the repo → **Validate data** → the run with the red ✗.
2. **The log.** On the **Details** page, click the **Run validator** step to open it, then scroll to the block that starts `DATA VALIDATION FAILED`. Each problem has two lines: `ERROR` (or `WARNING`) with the file, row and column, then what's wrong.
3. **The full report.** At the bottom of the Summary page, under **Artifacts**, click **validation-report** to download a zip. Open `validate.html` from it in your browser. It also counts the files in each experiment's `raw/` folder.

In a pull request, the **Files changed** tab also marks each problem next to the file it's in.

Fix each problem as in [Step 6](#step-6-fix-anything-the-reviewer-asks-for). **ERROR**s block the merge. **WARNING**s don't block your upload, but read them. If the step with the red ✗ is **Plate-reader parser tests** or **Upload tests** rather than **Run validator**, the problem is in the pipeline code, not in your data: post the link in Slack for the data manager.

| The check says | It means | Fix |
|---|---|---|
| `Plate-reader file name must start with the date the plate was started` | An export name has no date in front | Rename it, e.g. `20271021_plate1_T0.txt` |
| `Plate-reader file without a timepoint in its name` | An export isn't named `…_T<hours>` | Rename it, e.g. `20271021_plate1_T0.txt` |
| `Plate-reader files but no plate metadata sheet` | The sheet is missing or misnamed | Add `plate_metadata_<EXPERIMENT_ID>.csv` |
| `Plate '…' started … has plate-reader files but no rows in the plate metadata sheet` | A date + plate in the file names isn't in the sheet | Make the `date` and `plate` columns match the file names (`plate1` = `1`) |
| `Plate '…' on … is in the metadata sheet but has no plate-reader files` | The sheet lists a plate with no files | Upload its files, or fix the date or plate label |
| `No sample well with this date, plate and well in the plate metadata sheet` | A size row doesn't match an oyster well | Fix `date`/`plate`/`well` in the size sheet |
| `No plate with this date and plate label in the plate metadata sheet` (temperature log) | A temperature row names a plate that doesn't exist | Fix `date`/`plate` in the temperature log |
| `timepoint_h must be the hours since T0` / `temperature_c must be a number` | A temperature row isn't a number | Write numbers only (`1.5`, `36.2`) |
| WARNING `No temperature log` / `fewer than 3 readings` / `averaged more than 2 °C from their target` | Temperatures are missing, too few, or off target | Add the readings; for a real excursion, explain it in `sop_deviations` or `run_notes` |
| `Don't upload this table: it is built by code` | A `resazurin_runs`/`resazurin_reads`/`measurements` table built by code is in `raw/` | Remove it |
| `raw/ has no subfolders` | A file is in a folder inside `raw/` | Move it directly into `raw/` |
| `Value not found in … - add it to metadata/… first` | A value must match an existing record (e.g. the experiment) | Add it there first |
| `No node metadata file` / `No row in metadata/nodes/<NODE>.csv is in force for plates started …` | Your node has no setup file, or none of its rows starts on or before that plate's start date | Add the file or a row with an earlier `valid_from` ([Step 3](#step-3-new-experiment-register-it-same-branch), item 3) |
| `Experiment is not registered` | No row in `experiments.csv` | Do [Step 3](#step-3-new-experiment-register-it-same-branch) |
| `Experiment folder needs a README.md` / `rename … to README.md` | README missing, or saved under another name (e.g. `experiment_README.md`) | Name it exactly `README.md`, in the experiment folder |
| `Blank cell - write NA …` | Empty cells in a standard table | Type `NA` in them |
| `Not in controlled vocabulary '…'` | A value isn't on the allowed list | Copy it from [`vocab.csv`](../metadata/vocab.csv) (capitals matter) |
| `Missing column(s)` / `Unexpected column(s)` / `out of dictionary order` | The header doesn't match the template | Paste the template's header row back in |
| `File name must be {table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv` | A table's name is wrong | Rename it and upload it again |
| `Required value is NA` | A required column is `NA` | Fill it in; if truly unknown, set the row's `qc_flag` to `9` and say why in `notes` |
| `qc_flag 3/4 needs an explanation in notes` | A flagged row has no reason | Write the reason in `notes` (`run_notes` for `run_qc_flag`) |
| `Date must be YYYY-MM-DD` | Excel changed a date (in `metadata/experiments.csv` Excel rewrites **every** row's dates) | Fix the dates in GitHub's ✎ editor or a text editor; never save `experiments.csv` or node files in Excel ([Excel tips](#3-other-data-tables)) |
| `… must be the same for every well of a plate` | Run details (`temperature_c`, `operator`, `reagent_lot` …) differ between wells of one plate | Make them the same for the whole plate; a plate at another temperature needs its own plate label |
| WARNING `plate(s) have no T0 file, so their first read is used as the baseline` | The first read isn't named `T0` | Fine if the first read really was later (e.g. `T0.5`); otherwise rename it `T0` |
| `Committed raw file was modified` | You edited an already-merged file | Undo it and add a `_v2` instead ([section 6](#6-adding-more-later-and-fixing-mistakes)) |

---

## 6. Adding more later, and fixing mistakes

Merged files in `raw/` are **never edited**, so there's always a record of what was submitted. The code always uses the highest version.

- **More days of the same experiment:** upload the new plate-reader files to the same `raw/` folder, with a **new** metadata sheet, size sheet and temperature log for just the new plates, named with the new date on the end: `plate_metadata_C1-UW-heatpriming_20271104.csv`, `sizes_C1-UW-heatpriming_20271104.csv`, `temperature_C1-UW-heatpriming_20271104.csv`. All of an experiment's sheets are combined.
- **A mistake in a merged file:** upload a **complete** corrected copy (all rows, not just the changed ones) with the next version number, in the same `raw/` folder, on a new branch (e.g. `fix/C1-UW-heatpriming-sizes`): `plate_metadata_C1-UW-heatpriming_v2.csv`, or `samples_…_20271021_v1.csv` → `…_v2.csv`. Say in the pull request what changed and why, and add a line to the experiment README's **Change log**. v1 stays as the record.
- **A bad plate-reader file that's already merged:** tell the data manager; they will mark it `EXCLUDED`.

---

## 7. Names and IDs

**People, plate readers, gear, bags and sites have no codes**: describe them once in your node's file, `metadata/nodes/<NODE>.csv`, and use initials for people. For the codes that remain, type them exactly: **capital letters** for codes (`UW`, `RZ`, `ATL`) and the **hyphens** shown. **Every code in use, and the next free code for each node, is in the [ID log](../metadata/ID_LOG.md)**; how each is built is in [`metadata/id_scheme.csv`](../metadata/id_scheme.csv). **Never reuse an ID**, even after the original is gone.

| ID | Pattern | Example | Who makes it |
|---|---|---|---|
| Experiment | `C{cycle}-{NODE}-{shortname}` (shortname: lowercase letters and numbers, e.g. `heatpriming`, `rzpilot`, `larvae2027`) | `C1-UW-heatpriming` | You (check the ID log) |
| Family | `{CYCLE}-{NODE}-F{nnn}` (or your node's own family label) | `C1-VIMS-F012` | Producing node |
| Tagged animal | `{family_id}-T{nnnn}` | `C1-ARS-F031-T0458` | Producing node |
| Tissue sample | `{CYCLE}-{NODE}-S{nnnnn}` | `C1-UW-S00412` | Pre-printed labels |
| Resazurin run / plate | `{NODE}-RZ-{YYYYMMDD}-{nn}` / `{run_id}-P{n}` | `UW-RZ-20271021-01-P3` | The code: one run per start date and temperature |
| Oyster in a resazurin run / its measurement | `{plate_id}-{well}` (tagged oysters: `{animal_id}-{YYYYMMDD}-{nn}`) | `UW-RZ-20271021-01-P3-B4` | The code, from the plate and well: no ID to assign, however many oysters |

| Folder or name | Pattern | Example |
|---|---|---|
| Experiment folder | `data/<NODE>/<EXPERIMENT_ID>/`, holding `README.md`, `raw/` (everything you upload, no subfolders) and `processed/` (written by code; don't add files) | `data/UW/C1-UW-heatpriming/` |
| Node folder | `ARS`, `NOAA`, `TAMU`, `UW`, `VIMS`, or `hub` for cross-node work | `UW` |
| Resazurin files | `<start date>_plate<n>_T<hours>.txt`, `plate_metadata_<EXPERIMENT_ID>.csv`, `sizes_<EXPERIMENT_ID>.csv`, `temperature_<EXPERIMENT_ID>.csv` | `20271021_plate1_T0.txt` |
| Other tables | `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v{n}.csv` | `samples_C1-UW-heatpriming_20271021_v1.csv` |
| Branch | `upload/<EXPERIMENT_ID>-<YYYYMMDD>`; corrections `fix/<EXPERIMENT_ID>-<what>` | `upload/C1-UW-heatpriming-20271021` |
| Commit message | What you did, in a few words | `Add C1-UW-heatpriming run 2027-10-21` |
| Pull request title | `<EXPERIMENT_ID> <what> <date>` | `C1-UW-heatpriming resazurin run 2027-10-21` |

---

## 8. When things go wrong

| What you see | What it means | What to do |
|---|---|---|
| **"Push rejected"** or **"newer commits on the remote"** (Desktop) | GitHub has changes your computer doesn't (usually the report robot's commit) | **Pull origin**, then **Push origin** again |
| **You committed to `main`** (Desktop) | `main` is locked, so the push fails | **Branch → New Branch**, choose **Bring my changes**, push the new branch |
| **"Protected branch"** (website) | You tried to save straight to `main` | Choose **Create a new branch for this commit and start a pull request** |
| **Merge conflict** | Two people changed the same file | Don't fix it yourself: post the PR link in Slack |
| **Red ✗ on your pull request** | The check found a problem | [Section 5](#5-reading-the-automatic-check) |
| **Wrong file uploaded** (before merge) | Nothing is in `main` yet | Upload the right file with the same name to your branch, or delete the wrong one ([Step 6](#step-6-fix-anything-the-reviewer-asks-for)) |
| **A file you didn't touch under Changes** (Desktop) | Usually `.DS_Store` or an Excel lock file (`~$…`) | Untick it before committing |
| **You can't see the repo** | Your invitation isn't accepted yet | Check your email, or ask the data manager to resend it |

Anything else: ask in the project Slack channel, with your pull request link.

---

## 9. Quick reference card

| | |
|---|---|
| Repo | `github.com/oyster-broodstock/predictive-phenotyping` |
| Where files go | `data/<NODE>/<EXPERIMENT_ID>/raw/` (no subfolders; one experiment = one folder) |
| Resazurin files | `<start date>_plate<n>_T<hours>.txt` · `plate_metadata_<EXP>.csv` · `sizes_<EXP>.csv` · `temperature_<EXP>.csv` |
| Other tables | `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v1.csv` (date = day collected) |
| Codes | [ID log](../metadata/ID_LOG.md) |
| Plate reader, operator, gear, site, oyster source | Once per node in [`metadata/nodes/<NODE>.csv`](../metadata/nodes/); add a row with a new `valid_from` when something changes |
| Branch / PR title | `upload/<EXPERIMENT_ID>-<YYYYMMDD>` / `<EXPERIMENT_ID> <what> <date>` |
| Empty cell | `NA` in tables (empty is fine in the resazurin sheets) |
| Dates | `YYYY-MM-DD` in tables; `YYYYMMDD` in file names and the resazurin sheets |
| QC flags | 1 pass · 2 not checked · 3 suspect · 4 fail · 9 missing |
| No SOP deviations | `none` |
| Bad plate-reader file | add `EXCLUDED` to its name |
| Correction after merge | new `_v2` file; never edit v1 |
| Desktop routine | Pull before you start · Commit · Push when done |
| Your own R analysis | `analyses/<NODE>/<EXPERIMENT_ID>/<topic>.Rmd`, from the template; branch `analysis/<EXPERIMENT_ID>-<topic>` ([analysis guide](../analyses/README.md)) |
| Help | Project Slack channel, with your pull request link |
