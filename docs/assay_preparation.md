# Assay preparation

Everything to have ready **before** a resazurin run, following the [Resazurin SOP](sop/resazurin_SOP.md) (v0.1 draft, 29 Oct 2026). Work down the lists and tick each box. Section numbers in brackets (§) point to the SOP.

[← Back to the main page](../README.md) · Next: [upload guide](upload_guide.md) · Print: [2-page field sheet (PDF)](resazurin_field_sheet.pdf)

**Contents:** [1. Download the templates](#1-download-the-templates) · [2. Plan the run](#2-plan-the-run) · [3. Reagents](#3-reagents) · [4. Instruments](#4-instruments) · [5. Supplies](#5-supplies-for-the-day) · [6. Day before](#6-the-day-before) · [Open SOP decisions](#open-sop-decisions)

---

## 1. Download the templates

| What | Use it for | Get it |
|---|---|---|
| **Resazurin SOP** | The method itself; read it before your first run and after each revision | [Read `resazurin_SOP.md`](sop/resazurin_SOP.md) |
| **Datasheet** (Excel workbook) | Everything you record about the run: run details, plate map, sizes, temperatures, survival. One per experiment | [⬇ Download `datasheet_TEMPLATE.xlsx`](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/templates/datasheet_TEMPLATE.xlsx) |
| **Field sheet** (2 pages) | Print it and fill it in by hand at the bench, then type it into the datasheet | [⬇ Download `resazurin_field_sheet.pdf`](https://github.com/oyster-broodstock/predictive-phenotyping/raw/main/docs/resazurin_field_sheet.pdf) |
| **Experiment README** | A short description of the experiment, for a new experiment only | [View `experiment_README.md`](templates/experiment_README.md) (open it, then **Copy raw file**) |
| CSV versions of the datasheet tabs | Only if you can't use Excel | [Runs](templates/run_sheet_TEMPLATE.csv) · [Wells](templates/plate_metadata_TEMPLATE.csv) · [Sizes](templates/sizes_TEMPLATE.csv) · [Temperatures](templates/temperature_TEMPLATE.csv) · [Survival](templates/survival_TEMPLATE.csv) (open one, then **Download raw file** ⬇) |

- [ ] **Save the datasheet** as `datasheet_<EXPERIMENT_ID>.xlsx`, e.g. `datasheet_C1-VIMS-heatpriming.xlsx`. Its **Start here** tab explains every column; yellow columns must be filled in.
- [ ] **Pick the experiment ID** if this is a new experiment: `C1-<NODE>-<shortname>`, e.g. `C1-VIMS-heatpriming` (lowercase letters and numbers after the node). Check it isn't taken in the [ID log](../metadata/ID_LOG.md#experiments). That's the only code you need: families can keep your node's own labels, and oysters are identified by their plate and well.
- [ ] **Print** the field sheet, one per run day.

## 2. Plan the run

- [ ] **Pretest done for this life stage and site** (§8): assay temperature, timing, volume and container chosen so the signal still rises at the last read and the largest oyster is fully under water. If not, run the pretest first and share the results with the workgroup.
- [ ] **Container** (§5.1): small seed (3-7 mm) in 96- or 48-well plates, read directly; juveniles (20-30 mm) in small cups or 12/24-well plates; adults (~70 mm) in cups or tripour beakers. Every container in a run gets the **same volume**.
- [ ] **Sample size** (§9.1): at least **20 oysters per experimental group** where possible. Check your site's plan in SOP Appendix C.
- [ ] **Blanks** (§9.1): plates, **3 to 8 blank wells per plate**, spread across the plate; cups, **5 to 10 blank cups per temperature or treatment**.
- [ ] **Randomize** (§9.1, required): families across plates or cups, the plate loading order, and incubator positions. Keep the randomization file (on Drive) and record Y/N for each on the datasheet's Runs tab.
- [ ] **Controls**: if treatments span several days, include a control every day.
- [ ] **Plate map** (§9.2): fill in the datasheet's **Wells** tab before the run (date, plate, well, blank or sample, family, treatment). The plates are numbered `P01`, `P02` … for the day.
- [ ] **Time course** (§9.5): read at T0 and then every 30 minutes for 4 hours: T0, T0.5, T1 … T4, **9 reads per plate**. Cups (§9.6): a 250 µL aliquot per cup at each time point, total 2.25 mL, small compared with the cup volume.
- [ ] **Tissue banking** (§14): plan which oysters or tissues are banked at this time point for the other phenotyping.

## 3. Reagents

**Resazurin stock, 50 mg/mL, 10 mL (§6.1)**

- [ ] Weigh **0.5 g resazurin sodium salt** into a light-protected tube; add **10 mL DI water** and **10 µL DMSO**; vortex.
- [ ] Some salt won't dissolve. That is expected: let it settle and pipette from the top. Note it on the reagent log.
- [ ] Label: name, concentration, **lot number**, date, initials. This is your **stock ID**.
- [ ] Store dark at 4 °C or frozen.

**Seawater (§6.2)**

- [ ] DI water + Instant Ocean, or natural seawater filtered to < 1 µm.
- [ ] Adjust to the target salinity (default **23-25 ppt**) and **write down the measured salinity**.

**Working solution, ~0.11 mg/mL (§6.3)**

| Component | 150 mL | 500 mL | 1 L |
|---|---|---|---|
| Seawater (measured salinity) | 148 mL | 493.3 mL | 986.7 mL |
| Resazurin stock (50 mg/mL) | 333 µL | 1.11 mL | 2.22 mL |
| DMSO | 150 µL | 500 µL | 1.0 mL |
| 100x Pen/Strep + 100x Fungizone mix | 1.5 mL | 5.0 mL | 10 mL |

- [ ] Make enough for every well or cup plus extra: volume per container × (oysters + blanks) × 1.2.
- [ ] Thaw the antibiotic/antifungal aliquots in the dark first.
- [ ] Mix, protect from light, store at **4 °C**, use within **7 days**. Label it with a **batch ID** and the date.
- [ ] Use it **straight from 4 °C** on the day (every site starts at the same solution temperature).
- [ ] Have the lot numbers ready: **resazurin, DMSO, antibiotic mix** (§6.4).

## 4. Instruments

**Plate reader (§5.3, §7, §9.4)**

- [ ] **Your node file is current** ([how to check](upload_guide.md#2-check-your-nodes-setup-file)): [`metadata/nodes/<NODE>.csv`](../metadata/nodes/) has the right plate reader (make, model, serial), usual operator, gear, site and oyster source for the run date. A new or borrowed reader, new gear or a new cohort: add a row in your upload.
- [ ] **Qualified** with the common instrument-check samples (§7.2): linearity across the colour range, within-run and between-day CV. Results shared with the workgroup.
- [ ] A read protocol saved under a standard name, e.g. **`OysterCAP_Resazurin_v1`**: fluorescence, endpoint, **top read, lid off**, excitation **528-530 nm**, emission **590-595 nm** (e.g. 528/20 and 590/20 filters).
- [ ] **Gain fixed** for every read of the run (**no auto-gain** between time points). Write it down.
- [ ] A test export opens and is read by the pipeline (export as `.xlsx`, `.csv` or text, not Gen5 `.xpt`). Optional check: knit `pipeline/resazurin/plate_reader.Rmd` with the `files` parameter set to the folder ([technical guide](technical.md#11-build-upload-files--runs-reads-and-measurements)).

**Incubator (§5.4, §7.3)**

- [ ] Set to the assay temperature and **mapped** with loggers at several shelf positions (mean, range, time to recover after the door opens).
- [ ] Room for every plate or cup of the run.
- [ ] A **temperature logger** inside for the run; note its ID.

**Thermometer and camera (§5.2, §11.1)**

- [ ] Probe thermometer for the temperature in a **sentinel well or blank** at every read.
- [ ] Camera or phone on a **fixed copy stand**, parallel to the bench, consistent light and a contrasting background; **scale bar (mm)** and ID card for each photo.
- [ ] ImageJ (Fiji) installed for shell area (§11.2).

## 5. Supplies for the day

- [ ] Plates or cups (the same catalogue item at every site, §5.1), lids or seals for cup read-plates
- [ ] Multichannel pipette and tips; serological pipettes or graduated cylinders for cups
- [ ] Amber bottles or foil
- [ ] Forceps, petri dishes, DI water and a dissecting microscope (survival, §10)
- [ ] Gloves, goggles and lab coat (§4); a box for tips (broken-glass box)
- [ ] Printed field sheet, timer, labels for plates (run ID and plate number)
- [ ] Flash drive for the exports (back up the same day)

## 6. The day before

- [ ] Working solution made (or still within 7 days) and at 4 °C
- [ ] Incubator at temperature, logger running
- [ ] Wells tab (plate map) filled in and printed or on the field sheet
- [ ] Reader protocol loaded, gain decided
- [ ] Oysters to be assayed identified, and the families randomized to plates

Then run the assay following the SOP (the [field sheet](resazurin_field_sheet.pdf) lists the steps), and upload it with the [upload guide](upload_guide.md).

---

## Open SOP decisions

The SOP is a draft. These are still open (SOP §15), so record what you did on the datasheet and in `sop_deviations`. When the workgroup settles one, edit the [SOP](sop/resazurin_SOP.md) with a pull request ([how](sop/README.md)) and update this list.

| Open item | What to record meanwhile |
|---|---|
| Assay temperature (36 °C proposed; may be too hot), sustained or ramp | `temperature_c` on the Runs tab |
| Excitation/emission pair (528/590 or 530/595) | `excitation_nm`, `emission_nm` and bandwidths |
| Container catalogue numbers and volumes per stage | `container`, `volume_ul`; catalogue number in `run_notes` |
| One reagent lot for all sites | `resazurin_lot`, `dmso_lot`, `antibiotic_lot` |
| Temperature logger model | `logger_id` |
| Instrument-check panel acceptance criteria | Qualification results on Drive |
| Paper vs electronic worksheet | The field sheet (paper) + datasheet (typed) |
