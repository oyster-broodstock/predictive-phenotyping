# Resazurin SOP: Standardized Resazurin Metabolic Assay for Oyster Phenotyping

<!-- This is the working copy of the SOP. Revise it here through pull requests (see docs/sop/README.md), and add a line to the
     revision history at the end with every change. Section numbers are used by the datasheet, the field sheet, the checklists
     and the pipeline's messages, so keep them stable or update those references in the same pull request. -->

> **Working copy on GitHub.** Revise it with a pull request, as in the [SOP README](README.md). Companion pages: [assay preparation checklist](../assay_preparation.md) · [field sheet (PDF)](../resazurin_field_sheet.pdf) · [datasheet template](../templates/datasheet_TEMPLATE.xlsx) (the run worksheet of Appendix A) · [upload guide](../upload_guide.md)

**Oyster CAP (USDA NIFA AFRI SAS) R&D Workgroup**

**Version:** 0.1.2 DRAFT for workgroup revision, prepared 29 October 2026, revised 4 December 2026

**Pilot:** Hands-on pilot and training at VIMS, 11 November 2026

**Based on:** Roberts Lab Resazurin Assay protocol (updated 13 August 2025; adapted from Renquist et al. 2013), the "Resazurin Assay Standardization Considerations" document, and the R&D workgroup meeting of 29 October 2026.

*Items marked **\[DECISION NEEDED\]** are not yet settled by the workgroup. Items marked **\[PRETEST\]** must be resolved with data before the first production run.*

## 1. Purpose and scope

This SOP standardizes the resazurin reduction assay used to measure metabolic activity and thermal stress response in Eastern oyster (*Crassostrea virginica*) and Pacific oyster (Crassostrea gigas) families across all participating institutions (VIMS, Texas A&M, OSU/POGS, ARS, UW). The goal is that values generated in different labs, on different instruments, and at different life stages can be compared and analyzed together.

The SOP covers reagent preparation and QC, instrument and incubator qualification, stage-specific pretests, the assay-day procedure for plates and for cups, survival scoring, size normalization, data recording, and analysis. The broader non-resazurin phenotyping battery, field-monitoring standards, and predictive performance thresholds are outside the scope of this version (see Section 15).

## 2. Principle

Resazurin (blue, weakly fluorescent) is reduced to resorufin (pink, strongly fluorescent) by metabolically active cells. The increase in fluorescence over time, corrected for blanks and normalized to animal size, is used as a proxy for metabolic rate. Because the signal plateaus once most resazurin is reduced, assay temperature, duration, solution volume and animal size must be chosen so that all readings fall within the linear range of both the reaction and the plate reader.

## 3. Roles and responsibilities

- **Site assay lead (one per institution):** owns local execution of this SOP, completes the equipment inventory, runs the pretests, and signs off each run worksheet.

- **Operators:** perform the assay and record data in real time on the run worksheet. Texas operators will complete hands-on training at the VIMS pilot before running production assays.

- **R&D workgroup:** maintains this SOP, distributes common instrument-check samples, and reviews pretest and QC results across sites.

## 4. Safety and waste

- Wear gloves at all times. Add safety goggles and a lab coat whenever splashing is possible (preparing stock, pouring working solution, cup transfers).

- Liquid waste: dispose in the lab sink with DI water rinse, unless local EH&S rules require otherwise.

- Solid waste: tubes and gloves with residual resazurin go in regular trash. Pipette tips go in the broken-glass box.

- DMSO penetrates skin and carries dissolved compounds with it. Handle stock with gloves.

## 5. Equipment and supplies

### 5.1 Common purchasing list

Plates and cups are chosen by animal size so that animals are fully submerged. All sites should buy the same catalog items where possible. **\[DECISION NEEDED\]**: final catalog numbers and solution volumes per container.

| Life stage / size                        | Container                                                                | Approx. working solution volume                  | Notes                                                    |
|------------------------------------------|--------------------------------------------------------------------------|--------------------------------------------------|----------------------------------------------------------|
| Small seed, about 3 to 5 mm (up to 7 mm) | 96-well or 48-well plate (black or clear, same type at all sites)        | To be set \[PRETEST\]                            | Read directly in plate                                   |
| Juveniles, about 20 to 30 mm             | Small plastic cups (or 12/24-well plates if animals fit fully submerged) | To be set \[PRETEST\]                            | 250 µL aliquots transferred to 96-well plate for reading |
| Adults, about 70 mm                      | Larger plastic cups or tripour beakers                                   | To be set by largest expected animal \[PRETEST\] | Same volume for every animal in a run                    |

### 5.2 Other supplies

- Resazurin sodium salt (single lot for all sites, see 6.4)

- DMSO, molecular grade

- 100x Penicillin/Streptomycin and 100x Fungizone (amphotericin B)

- Instant Ocean or filtered seawater (\<1 µm); refractometer or salinity meter

- Multichannel pipette (for plates and cup aliquots), serological pipettes, graduated cylinders

- Amber bottles or foil for light protection

- Forceps, petri dishes, dissecting microscope (survival scoring)

- Camera or phone on a fixed copy stand, scale bar and ID card (sizing images)

- Temperature loggers for incubators and a probe thermometer for wells/cups. HOBO loggers and low-cost networked sensors (about \$60) were suggested; **\[DECISION NEEDED\]** on a common model.

### 5.3 Plate reader requirements

Identical readers are not required, but each reader must be documented (Appendix B) and pass the instrument qualification in Section 7. The reader must support top-read fluorescence at excitation about 528 to 530 nm and emission about 590 to 595 nm. Record whether wavelengths are set by fixed filters or are software selectable, and the bandwidths used.

### 5.4 Incubators

Record make, model, interior capacity (number of plates or cups), airflow (fan or still), and measured temperature variability (Appendix B). Confirm that capacity is sufficient for adult cups at the planned throughput. Map temperature at several shelf positions during the pretest.

## 6. Reagents

### 6.1 Resazurin stock solution (50 mg/mL, 10 mL)

1.  Weigh 0.5 g resazurin sodium salt into a light-protected tube.

2.  Add 10 mL DI water and 10 µL DMSO (0.1%).

3.  Vortex thoroughly. **Some salt will not go into solution at this concentration. This is expected.** Note it on the reagent log; let undissolved material settle and pipette from the supernatant.

4.  Label with name, concentration, lot number, date, and preparer initials.

5.  Store in the dark at 4°C or frozen. The same stock may be used across trials; record the stock ID on every run worksheet.

### 6.2 Seawater for working solution

- Use DI water with Instant Ocean, or natural seawater filtered to \<1 µm.

- Adjust to the target salinity for the run (default 23 to 25 ppt unless the site's ambient condition is specified otherwise) and **record the measured salinity** every time a batch is made.

- **\[PRETEST\]** Effect of salinity on the working solution signal, required if sites target different salinities.

### 6.3 Working resazurin solution

Final composition per volume V: seawater V x 0.98666, stock resazurin V x 0.00222, DMSO V x 0.001, antibiotic/antifungal mix V x 0.01 (final concentration about 0.11 mg/mL resazurin).

| Component                           | Per 150 mL | Per 500 mL | Per 1 L  |
|-------------------------------------|------------|------------|----------|
| Seawater (recorded salinity)        | 148 mL     | 493.3 mL   | 986.7 mL |
| Resazurin stock (50 mg/mL)          | 333 µL     | 1.11 mL    | 2.22 mL  |
| DMSO                                | 150 µL     | 500 µL     | 1.0 mL   |
| 100x Pen/Strep + 100x Fungizone mix | 1.5 mL     | 5.0 mL     | 10 mL    |

- Thaw antibiotic/antifungal aliquots in the dark before use.

- Mix, protect from light, and store at 4°C. Use within 7 days of preparation.

- **Standardized starting temperature:** working solution is stored at 4°C and used directly from 4°C at the start of every run, so all sites begin from the same solution temperature. Record the solution temperature at the time of filling. **\[PRETEST\]** If a site cannot start from 4°C, stability of the working solution at other temperatures must be tested first.

- Record working solution batch ID, preparation date, salinity, and stock ID on the run worksheet.

### 6.4 Reagent lot harmonization

**\[DECISION NEEDED\]**: The workgroup is considering buying one large lot of resazurin (and ideally DMSO and antibiotic mix) and distributing it to all sites. Until decided, every site records manufacturer, catalog number and lot number.

## 7. Instrument qualification (before the first run)

There is no biological reference standard for this assay, so absolute accuracy cannot be established. Qualification instead tests that each plate reader responds linearly across the assay's color range, that technical precision is acceptable, and that no site is reading a flat (saturated or below detection) signal.

### 7.1 Common instrument-check samples

1.  The R&D workgroup prepares a large pooled set of samples spanning the full color range of the assay (fully blue, unreduced working solution through fully pink, reduced), using at least 6 to 8 levels.

2.  Each level is subaliquoted. **\[PRETEST\]** Before distribution, compare fresh versus frozen/thawed aliquots run side by side. Frozen-sample stability is untested; distribution proceeds only if frozen aliquots match fresh ones.

3.  Aliquots are shipped frozen, in the dark, with a temperature record.

### 7.2 Qualification run

1.  Thaw aliquots in the dark, mix, and load each level in triplicate into the site's assay plate type, using the same volume as an assay read.

2.  Read with the site's standard protocol (Section 9.4).

3.  Repeat on at least two separate days to estimate inter-assay precision.

4.  Report: linearity (R<sup>2</sup> across levels), lowest and highest distinguishable levels (detection and saturation limits), within-run CV per level, and between-day CV.

**\[DECISION NEEDED\]** Acceptance criteria (for example, CV threshold) and whether a check panel accompanies each major sampling point; frequency was not finalized.

### 7.3 Incubator temperature mapping

Run loggers at several positions in each incubator for at least one full assay duration at the planned assay temperature. Record mean, range, and time to reach setpoint after the door is opened.

## 8. Stage-specific pretests

Before full runs at each life stage and site, run a pretest with representative individuals (for example, a mix of small and large animals from several families) to establish conditions. The pretest must determine:

1.  **Assay temperature.** No assay temperature has been selected. 36°C was proposed but may be too hot. The chosen temperature must produce several readings before resazurin reduction plateaus, and may differ by ambient environment and life stage. **\[DECISION NEEDED\]** Whether the assay uses a sustained elevated temperature or a ramp, and whether a separate thermal-tolerance test is added.

2.  **Timing.** Confirm that fluorescence increases measurably over the read interval and does not plateau before the final reading.

3.  **Volume and container.** Confirm the largest expected animal is fully submerged and the signal stays within the reader's linear range.

4.  **Size normalization subsample.** Measure additional dimensions (length, width, depth) on a subsample (about 100 animals proposed) alongside image area, to test whether area is an adequate normalizer. This is under evaluation, not a final requirement.

5.  **Cup aliquot holding.** For the cup format, confirm that 250 µL aliquots held at 4°C in the dark give the same reading after the holding period as when read immediately.

Record pretest conditions and outcomes on the run worksheet and share with the workgroup before production runs.

## 9. Assay procedure

### 9.1 Experimental design and randomization

- Minimum n = 20 animals per experimental group where possible. Planned per-family sample sizes by site are in Appendix C.

- **Randomize families across plates/cups and randomize plate loading order and incubator position. This is required.** Record on the worksheet that randomization was done (Y/N) and keep the randomization file.

- When treatments span multiple days, include a control treatment every day.

- Blanks (working solution, no animal): plates, 3 to 8 blank wells per plate distributed across the plate; cups, 5 to 10 blank cups per temperature/treatment.

### 9.2 Sample preparation

1.  Record source tank, family, treatment, tag ID (if tagged) and sample ID for every animal.

2.  Place animals in labeled plates or cups following the randomized layout.

3.  Complete the plate map or cup map on the worksheet, including blank positions. Cup-to-well mapping must be preserved for every reading.

4.  Photograph each animal (Section 11) with a scale bar and ID card, then return it to its well or cup.

5.  Bank tissue or reserve animals for the non-resazurin phenotyping battery as specified in the sampling plan (Section 14).

### 9.3 Adding working solution

1.  Use working solution directly from 4°C storage (6.3). Record its temperature.

2.  Fill wells with a multichannel pipette, or cups with a serological pipette or graduated cylinder, to the volume set in the pretest. Every container in a run receives the same volume.

3.  Record the clock time at which filling started and finished for each plate or cup set.

### 9.4 Plate reader settings

- Fluorescence, endpoint read, top read, lid off.

- Excitation 528 to 530 nm, emission 590 to 595 nm (for example, 528/20 excitation and 590/20 emission filters). **\[DECISION NEEDED\]** Harmonize to one wavelength pair across sites; record the exact wavelengths and bandwidths used.

- Record gain/sensitivity and keep it fixed for all reads within a run (do not use auto-gain between time points).

- Save the read protocol under a standard name in the instrument software, for example OysterCAP_Resazurin_v1.

### 9.5 Time course: animals in plates (small seed)

1.  Read the plate immediately after filling. This T0 read is critical.

2.  Place the plate in the incubator at the assay temperature. Record time in, incubator ID and shelf position.

3.  Read every 30 minutes for 4 hours (T0, T0.5, T1 ... T4; 9 reads). At each read record time out of the incubator, time back in, and the temperature in a sentinel well or adjacent blank.

4.  Keep time outside the incubator as short and as consistent as possible.

### 9.6 Time course: animals in cups (juveniles and adults)

1.  At T0, gently mix and transfer 250 µL from each cup to its mapped well in a 96-well read plate.

2.  Place cups in the incubator at the assay temperature. Record time in, incubator ID and positions.

3.  Every 30 minutes for 4 hours, remove 250 µL from each cup into a new read plate following the same map. Record time and cup temperature at each sampling.

4.  Seal each read plate, label it with run ID and time point, and store at 4°C in the dark.

5.  Read all plates for the run together at the end of the time course, in time-point order, using the same reader settings. **\[PRETEST\]** Holding stability must be confirmed (Section 8, item 5).

6.  Record the cumulative volume removed from each cup; total removal (9 x 250 µL = 2.25 mL) must be small relative to cup volume, or the volume plan must be adjusted.

### 9.7 Saving data

- Export each read as .xlsx or .csv named YYYYMMDD_Site_Stage_Temp_Plate##\_T##.xlsx (for example, 20261111_VIMS_juv_TEMP_P03_T1.5.xlsx).

- Back up immediately to a flash drive and upload the same day to the project data repository.

- **Data repository.** All resazurin data are submitted to the Oyster CAP GitHub repository, [oyster-broodstock/predictive-phenotyping](https://github.com/oyster-broodstock/predictive-phenotyping/blob/main/README.md). It is the permanent, version-controlled record for every site and the home of this SOP and the shared analysis code (Section 13). For each experiment, upload the plate-reader exports and the completed run datasheet (Appendix A) to `data/<NODE>/<EXPERIMENT_ID>/raw/` through a pull request; the repository checks each upload automatically and the data manager reviews it before it is merged. Step-by-step instructions, templates and the printable field sheet are linked from the repository's [front page](https://github.com/oyster-broodstock/predictive-phenotyping/blob/main/README.md). Images, ImageJ outlines, notebook scans and other files that are not data tables are kept in the experiment's folder on the project Google Drive and linked from the experiment's README in the repository; a few size photos may also be kept in the repository (Section 11.1).

## 10. Survival assessment

1.  Cups: check each animal at every time point. Plates: check at the end of the run.

2.  Remove the animal with forceps and examine it under a dissecting microscope in DI water in a petri dish.

3.  Tap the shell. Shell remains open: dead (1). Shell closes tightly, or closes after tapping: alive (0).

4.  Note any animal damaged by handling; flag it for exclusion.

5.  Record mortality as 0/1 with the time of observation.

## 11. Size measurement and normalization

Size is measured as **projected shell area** from 2D images. Area was favored over length or depth because length and depth definitions varied between labs, and depth/volume estimates add species, site and culture-condition bias. Tissue mass is biologically preferable but is not practical at roughly 2,700 animals per time point.

### 11.1 Imaging

- Fixed camera height on a copy stand, camera parallel to the surface, consistent lighting and contrasting background.

- Animal placed flat side down (left valve down) in the same orientation every time.

- Scale bar (mm) and an ID card in every frame.

- Name files with the sample ID. Retain all original images in the experiment's folder on the project Google Drive so measurements can be repeated or reanalyzed.

- **Size photos in the repository (optional).** A small number of size photos (for example, examples of each family or of unusual animals) may also be stored with the data, in a folder named `size_photos` inside the experiment's folder in the repository: `data/<NODE>/<EXPERIMENT_ID>/size_photos/`, next to `raw/`. Name them with the sample ID or plate and well (for example, `P01_A2.jpg`). These photos are for reference only: the repository does not check or analyze them, and the shell areas used in the analysis come from the Sizes tab of the run datasheet.

### 11.2 ImageJ measurement

1.  Open the image and set the scale from the scale bar (Analyze \> Set Scale, known distance in mm).

2.  Outline the shell with the polygon or freehand tool along the outer shell margin (or use thresholding with a documented threshold method, applied identically to all images).

3.  Analyze \> Measure; record area (mm<sup>2</sup>). Optionally record maximum shell length (Feret's diameter) as a secondary metric.

4.  Save the ROI set with the image so the outline can be audited.

**\[DECISION NEEDED\]** A detailed, prescriptive ImageJ guide (with example images and a macro if thresholding is used) will be attached as Appendix D after the pilot.

## 12. Data recording

Each run is recorded on the companion Resazurin Run Worksheet (Appendix A). **\[DECISION NEEDED\]** Paper versus electronic entry. Data files to be produced for every run:

- **Metadata:** sample ID, date, site, life stage, family, treatment, tank/batch, tag ID, species, plate/cup ID, well position, sample type (sample or blank).

- **Size:** sample ID, date, treatment, area (mm<sup>2</sup>), image file name.

- **Mortality:** sample ID, date, time point, 0/1 status, handling damage flag.

- **Fluorescence:** raw plate reader exports for every read.

- **Run conditions:** worksheet fields in Appendix A, temperature logger files.

## 13. Data analysis

1.  Read in fluorescence, metadata, size and mortality files and join by sample ID and well.

2.  Normalize each well's fluorescence at each time point to its own T0 value (samples and blanks).

3.  Calculate the mean normalized blank for each unit (plate x time point, or treatment x time point for cups).

4.  Subtract the unit's mean blank from each sample in the same unit and time point.

5.  Divide by shell area to size-normalize.

6.  Check that the time course is within the linear phase (no plateau) and flag runs that fail.

7.  Visualize and run statistics: treatment and family effects, and comparisons between animals that survived and died. A shared analysis script will be maintained in the project repository so all sites use the same code.

## 14. Sample banking and coordination with other phenotyping

- Bank samples at the same time points as the resazurin assay so that the non-resazurin phenotyping battery can be linked to individual or family assay results. **\[DECISION NEEDED\]** Contents of that battery and tissue types to bank.

- If gonad tissue is banked for DNA methylation work, note that cell composition (spermatogonia versus mature sperm) can confound results; collect material for histology or another measure of cell-type proportions, or isolate gametes.

- Site schedules, assay conditions, equipment and banking plans are tracked in the shared R&D coordination sheet.

## 15. Open items and deferred topics

| Item                                                                                | Status                 | Section |
|-------------------------------------------------------------------------------------|------------------------|---------|
| Assay temperature (36°C proposed; may be too hot), sustained vs ramp, by life stage | Decision after pretest | 8       |
| Excitation/emission harmonization (528/590 vs 530/595)                              | Decision needed        | 9.4     |
| Container catalog numbers and volumes per stage                                     | Decision after pretest | 5.1     |
| Single reagent lot for all sites                                                    | Decision needed        | 6.4     |
| Instrument-check panel: fresh vs frozen, acceptance criteria, frequency             | Pretest                | 7       |
| Temperature logger model                                                            | Decision needed        | 5.2     |
| Additional dimensions on ~100-animal subsample                                      | Test at workshop       | 8, 11   |
| Paper vs electronic worksheet                                                       | Decision needed        | 12      |
| Non-resazurin phenotyping battery and banking                                       | Decision needed        | 14      |
| Predictive performance thresholds (reviewer request)                                | Deferred               | n/a     |
| Minimum field-data standards and definition of a "stressor event"                   | Deferred               | n/a     |

## Appendix A. Run worksheet fields

The companion worksheet should capture, for each run:

- Run ID, site, date, operator(s), life stage, SOP version

- Stock ID; working solution batch ID, preparation date, salinity (ppt), and temperature at filling

- Reagent lot numbers (resazurin, DMSO, antibiotic mix)

- Plate reader ID, protocol name, excitation/emission wavelengths and bandwidths, gain

- Incubator ID, setpoint, logger ID

- Families randomized (Y/N); plate loading order randomized (Y/N); incubator positions randomized (Y/N)

- Plate map or cup-to-well map, including blanks

- For every plate/cup set at every time point: time out of incubator, time read (or aliquot taken), time back in, temperature in well/cup

- For cups: volume removed per time point, read-plate storage start and end times

- Survival checks with times

- Deviations from SOP and comments; sign-off by site assay lead

## Appendix B. Equipment inventory (one row per instrument)

| Site       | Plate reader make/model | Purchase year | Last service date | Software and version | Fluorescence (Y/N) | 528/530 nm ex and 590/595 nm em available | Fixed filter or software selectable | Incubator make/model, capacity, airflow | Measured temp variability |
|------------|-------------------------|---------------|-------------------|----------------------|--------------------|-------------------------------------------|-------------------------------------|-----------------------------------------|---------------------------|
| VIMS       |                         |               |                   |                      |                    |                                           |                                     |                                         |                           |
| Texas A&M  |                         |               |                   |                      |                    |                                           |                                     |                                         |                           |
| OSU / POGS |                         |               |                   |                      |                    |                                           |                                     |                                         |                           |
| ARS        |                         |               |                   |                      |                    |                                           |                                     |                                         |                           |
| UW         |                         |               |                   |                      |                    |                                           |                                     |                                         |                           |

## Appendix C. Site sampling plans (provisional)

Schedules differ across documents and are not final. Approximate plan: predeployment sampling at about 2 months and juvenile sampling at 3 to 4 months, with adult sampling at about 8 months (Texas/USDA) or 16 months (VIMS). First predictive phenotyping is planned around May to June (July at VIMS). Animal intake and priming are planned for January with a March to April spawning target; animal numbers remain uncertain.

|                                          | VIMS                        | Texas A&M               | POGS                     |
|------------------------------------------|-----------------------------|-------------------------|--------------------------|
| Time points                              | 1, 3, 6, 12, 18 months (5)  | 1.5, 3, 8 months (3)    | 6 mm and 15 to 20 mm (2) |
| Sample size per family                   | 12 to 30, depends on size   | TBD                     | TBD                      |
| Individuals tagged                       | Yes (likely not at 1 month) | Yes (3 and 8 months)    | Yes                      |
| Families                                 | 30 (primed and control)     | 15 (primed and control) | About 20                 |
| Ambient temp/salinity at each time point | TBD                         | TBD                     | TBD                      |
| Assay temperature and profile            | TBD                         | TBD                     | TBD                      |
| Additional tissue samples                | TBD                         | TBD                     | TBD                      |

## Appendix D. ImageJ size measurement guide

To be added after the 11 November pilot.

## References

- Roberts Lab. Resazurin Assay protocol (updated 13 August 2025). [<u>robertslab.github.io/resources/protocols/resazurin-assay</u>](https://robertslab.github.io/resources/protocols/resazurin-assay/)

- Resazurin Assay Standardization Considerations (R&D workgroup, Google Doc). [<u>Link</u>](https://docs.google.com/document/d/1S4rZrJYVlyYsMh5tjSfp6vpC1pNpZ2b1g2NgF_5kKWU/edit)

- Renquist et al. (2013). Original resazurin method adapted for the Roberts Lab protocol.

## Revision history

| Version | Date        | Changes                                                                                       |
|---------|-------------|-----------------------------------------------------------------------------------------------|
| 0.1     | 29 Oct 2026 | Initial draft from Roberts Lab protocol, considerations document and 29 Oct workgroup meeting |
| 0.1.1   | 4 Dec 2026  | 9.7: data repository decided: the Oyster CAP GitHub repository (oyster-broodstock/predictive-phenotyping), with a link to its front page |
| 0.1.2   | 4 Dec 2026  | 11.1: original images kept on the project Drive; a few size photos may go in a `size_photos` folder in the experiment's repository folder (not checked or analyzed) |
