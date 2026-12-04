#!/usr/bin/env python3
"""Make the resazurin upload templates in docs/templates/ from one column list.

    python3 pipeline/tools/make_templates.py

Writes:
  docs/templates/datasheet_TEMPLATE.xlsx   the datasheet workbook people fill in (tabs Start here, Runs, Wells,
                                           Sizes, Temperatures, Survival), with drop-down lists and column notes
  docs/templates/run_sheet_TEMPLATE.csv, plate_metadata_TEMPLATE.csv, sizes_TEMPLATE.csv,
  temperature_TEMPLATE.csv, survival_TEMPLATE.csv   the same tabs as CSV files, each with one example row

The columns follow the Resazurin SOP v0.1 run worksheet (Appendix A). pipeline/resazurin/build.Rmd reads them
(column names are matched loosely there, so older names still work). Edit COLUMNS below, then re-run this.
Needs openpyxl.
"""
import csv
import os

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "docs", "templates")

# (column, must fill?, what to write, example, drop-down list or None, SOP section)
COLUMNS = {
    "Runs": ("run_sheet", "One row per plate (or per cup set). Copy a row down for each plate; a row with an empty plate applies to every plate started that day.", [
        ("date", True, "Day the plate was started (its T0 read), YYYYMMDD, as in the file names", "20261111", None, "9.7"),
        ("plate", False, "Plate number as in the file names (P01, 1 or plate1). Leave empty to describe every plate of that date", "P01", None, "9.7"),
        ("temperature_c", True, "Assay (incubator setpoint) temperature, degC, number only", "36", None, "8"),
        ("life_stage", True, "seed, juvenile or adult", "juvenile", ["larva", "seed", "juvenile", "adult"], "8"),
        ("species", False, "CVIR (Eastern) or CGIG (Pacific)", "CVIR", ["CVIR", "CGIG"], "1"),
        ("container", True, "plate (animals in wells) or cup (250 uL aliquots read in a plate)", "plate", ["plate", "cup"], "9.5, 9.6"),
        ("sop_version", True, "Resazurin SOP version followed", "0.1", None, ""),
        ("operator", False, "Initials of who ran it (empty = the node file's operator)", "ASH", None, "A"),
        ("resazurin_lot", True, "Resazurin lot number", "MKCT1234", None, "6.4"),
        ("stock_id", True, "Resazurin stock solution ID (label on the tube)", "STK-2026-01", None, "6.1"),
        ("solution_batch_id", True, "Working solution batch ID", "WS-20261110-A", None, "6.3"),
        ("solution_prep_date", True, "Day the working solution was made, YYYY-MM-DD (use within 7 days)", "2026-11-10", None, "6.3"),
        ("salinity_ppt", True, "Measured salinity of the seawater, ppt", "24", None, "6.2"),
        ("solution_temp_c", True, "Working solution temperature when filling, degC (stored at 4 degC)", "4.5", None, "6.3"),
        ("dmso_lot", False, "DMSO lot number", "SHBQ5678", None, "A"),
        ("antibiotic_lot", False, "Pen/Strep + Fungizone lot number(s)", "2512345", None, "A"),
        ("volume_ul", True, "Working solution per well or cup, uL (same for every container in the run)", "1000", None, "9.3"),
        ("read_protocol", False, "Plate reader protocol name", "OysterCAP_Resazurin_v1", None, "9.4"),
        ("excitation_nm", True, "Excitation wavelength, nm", "530", None, "9.4"),
        ("emission_nm", True, "Emission wavelength, nm", "590", None, "9.4"),
        ("excitation_bandwidth_nm", False, "Excitation bandwidth, nm", "20", None, "9.4"),
        ("emission_bandwidth_nm", False, "Emission bandwidth, nm", "20", None, "9.4"),
        ("gain", True, "Gain, fixed for every read of the run (no auto-gain)", "50", None, "9.4"),
        ("incubator_id", True, "Incubator used", "INC-2", None, "5.4"),
        ("incubator_position", False, "Shelf or position in the incubator", "shelf 2 left", None, "9.5"),
        ("logger_id", False, "Temperature logger in the incubator", "HOBO-07", None, "5.2"),
        ("randomized_families", True, "Families randomized across plates or cups? Y or N", "Y", ["Y", "N"], "9.1"),
        ("randomized_loading", True, "Plate loading order randomized? Y or N", "Y", ["Y", "N"], "9.1"),
        ("randomized_positions", True, "Incubator positions randomized? Y or N", "Y", ["Y", "N"], "9.1"),
        ("fill_start", False, "Clock time filling started, HH:MM", "09:05", None, "9.3"),
        ("fill_end", False, "Clock time filling finished, HH:MM", "09:12", None, "9.3"),
        ("sop_deviations", True, "Every departure from the SOP, or exactly: none", "none", None, "A"),
        ("run_qc_flag", False, "Only if the run had a problem: 3 (suspect) or 4 (failed), with the reason in run_notes", "", ["3", "4"], ""),
        ("run_notes", False, "Anything else about the run", "", None, ""),
        ("signed_off_by", True, "Initials of the site assay lead who checked the worksheet", "HS", None, "3"),
    ]),
    "Wells": ("plate_metadata", "The plate map: one row per used well (blanks and oysters). Leave empty wells out. Add a column for anything else you want to compare (e.g. line).", [
        ("date", True, "Day the plate was started, YYYYMMDD", "20261111", None, "9.2"),
        ("plate", True, "Plate number as in the file names", "P01", None, "9.2"),
        ("well", True, "Well (A1 or A01)", "A2", None, "9.2"),
        ("well_type", True, "sample (an oyster) or blank (working solution only; 3 to 8 per plate, spread out)", "sample", ["sample", "blank"], "9.1"),
        ("family_id", True, "The oyster's family (empty for blanks)", "F12", None, "12"),
        ("treatment", True, "Treatment group (empty for blanks)", "primed", None, "12"),
        ("tank", False, "Source tank or batch", "T3", None, "9.2"),
        ("tag_id", False, "Only if the oyster has its own tag", "", None, "9.2"),
        ("sample_id", False, "Sample ID, if the oyster has one", "", None, "9.2"),
        ("cup_id", False, "Cups only: the cup this well's aliquots come from", "", None, "9.6"),
        ("blank_group", False, "Cups only: blanks and oysters corrected together (e.g. the treatment). Empty = by plate", "", None, "13.3"),
        ("exclude", False, "Y to leave a well out (spilled, wrong animal); reason in exclude_reason", "", ["Y"], ""),
        ("exclude_reason", False, "Why the well is left out", "", None, ""),
        ("notes", False, "Anything else about the well", "", None, ""),
    ]),
    "Sizes": ("sizes", "One row per oyster: its projected shell area measured in ImageJ from its photo.", [
        ("date", True, "Day the plate was started, YYYYMMDD (as on Wells)", "20261111", None, "11"),
        ("plate", True, "Plate number", "P01", None, "11"),
        ("well", True, "Well", "A2", None, "11"),
        ("shell_area_mm2", True, "Projected shell area, mm2 (ImageJ: Set Scale, outline, Measure)", "412.5", None, "11.2"),
        ("image_file", True, "File name of the photo (photos and ROI files go on Drive)", "20261111_P01_A2.jpg", None, "11.1"),
        ("feret_mm", False, "Optional: maximum shell length (Feret's diameter), mm", "28.4", None, "11.2"),
        ("qc_flag", False, "Only for a doubtful size: 3 (suspect) or 4 (bad), with the reason in notes", "", ["3", "4"], ""),
        ("notes", False, "Anything else", "", None, ""),
    ]),
    "Temperatures": ("temperature", "One row per plate per read: the times and the temperature in a sentinel well or adjacent blank.", [
        ("date", True, "Day the plate was started, YYYYMMDD", "20261111", None, "9.5"),
        ("plate", True, "Plate number", "P01", None, "9.5"),
        ("timepoint_h", True, "Hours since T0, as in the file name (T1.5 = 1.5)", "0.5", None, "9.5"),
        ("time_out", False, "Clock time the plate came out of the incubator, HH:MM", "09:41", None, "9.5"),
        ("read_time", False, "Clock time it was read (cups: aliquot taken), HH:MM", "09:42", None, "9.5"),
        ("time_in", False, "Clock time it went back in, HH:MM", "09:44", None, "9.5"),
        ("well", False, "Sentinel well or blank the temperature was measured in", "A1", None, "9.5"),
        ("temperature_c", True, "Temperature in the well or cup, degC, number only", "35.6", None, "9.5"),
        ("operator", False, "Initials of who measured", "ASH", None, ""),
        ("notes", False, "Anything else", "", None, ""),
    ]),
    "Survival": ("survival", "One row per oyster per check (plates: at the end of the run; cups: at every read).", [
        ("date", True, "Day the plate was started, YYYYMMDD", "20261111", None, "10"),
        ("plate", True, "Plate number", "P01", None, "10"),
        ("well", True, "Well", "A2", None, "10"),
        ("timepoint_h", True, "Hours since T0 of the check", "4", None, "10.1"),
        ("check_time", False, "Clock time of the check, HH:MM", "13:20", None, "10.5"),
        ("dead", True, "1 = dead (shell stays open after tapping), 0 = alive (closes)", "0", ["0", "1"], "10.3"),
        ("damaged", False, "Y if the oyster was damaged by handling (it is then left out)", "", ["Y"], "10.4"),
        ("operator", False, "Initials of who checked", "ASH", None, ""),
        ("notes", False, "Anything else", "", None, ""),
    ]),
}

MUST = PatternFill("solid", fgColor="FFE699")      # yellow: fill in
OPTIONAL = PatternFill("solid", fgColor="E7E6E6")  # grey: optional
TEXT_COLS = {"date", "plate", "well", "solution_prep_date", "fill_start", "fill_end", "time_out", "read_time", "time_in",
             "check_time", "family_id", "tank", "tag_id", "sample_id", "cup_id", "sop_version", "run_qc_flag", "qc_flag"}


def letter(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def main():
    wb = Workbook()
    start = wb.active
    start.title = "Start here"
    lines = [
        ("Oyster CAP resazurin datasheet (Resazurin SOP v0.1)", True),
        ("Save as datasheet_<EXPERIMENT_ID>.xlsx and upload it with the plate-reader files to data/<NODE>/<EXPERIMENT_ID>/raw/", False),
        ("", False),
        ("1. Fill in the five tabs: Runs, Wells, Sizes, Temperatures, Survival. Keep the tab and column names.", False),
        ("2. Yellow columns: fill in. Grey columns: optional. Hover over a column name for help.", False),
        ("3. One row per plate (Runs), per well (Wells), per oyster (Sizes), per plate read (Temperatures), per oyster check (Survival).", False),
        ("4. Dates are YYYYMMDD in date columns (20261111), except solution_prep_date (2026-11-10). The date and plate columns are already text, so Excel won't change them.", False),
        ("5. Numbers only in number columns: no units, no symbols. Initials only, never names.", False),
        ("6. Name plate-reader files like 20261111_VIMS_juv_36C_P01_T0.5.xlsx: start date first, plate as P##, hours since T0 at the end.", False),
        ("", False),
        ("Full guide: docs/upload_guide.md and docs/assay_preparation.md in the predictive-phenotyping repository.", False),
        ("", False),
        ("Every column", True),
    ]
    for r, (txt, bold) in enumerate(lines, 1):
        c = start.cell(row=r, column=1, value=txt)
        c.font = Font(bold=bold, size=14 if r == 1 else 11)
    r = len(lines) + 1
    for k, h in enumerate(["tab", "column", "fill in?", "what to write", "example", "SOP section"]):
        start.cell(row=r, column=k + 1, value=h).font = Font(bold=True)
    for tab, (_, _, cols) in COLUMNS.items():
        for name, must, what, ex, choices, sop in cols:
            r += 1
            for k, v in enumerate([tab, name, "yes" if must else "optional", what, ex, sop]):
                c = start.cell(row=r, column=k + 1, value=v)
                if k == 2:
                    c.fill = MUST if must else OPTIONAL
    for col, w in zip("ABCDEF", [14, 24, 10, 90, 24, 12]):
        start.column_dimensions[col].width = w

    for tab, (csv_name, about, cols) in COLUMNS.items():
        ws = wb.create_sheet(tab)
        for j, (name, must, what, ex, choices, sop) in enumerate(cols):
            c = ws.cell(row=1, column=j + 1, value=name)
            c.font = Font(bold=True)
            c.fill = MUST if must else OPTIONAL
            c.alignment = Alignment(horizontal="center")
            note = what + (f"\nExample: {ex}" if ex else "") + (f"\nSOP {sop}" if sop else "")
            c.comment = Comment(note, "Oyster CAP", width=300, height=110)
            ws.column_dimensions[letter(j)].width = max(12, len(name) + 4)
            if name in TEXT_COLS:
                for row in range(2, 1001):
                    ws.cell(row=row, column=j + 1).number_format = "@"
            if choices:
                dv = DataValidation(type="list", formula1='"' + ",".join(choices) + '"', allow_blank=True,
                                    error=f"Choose one of: {', '.join(choices)}", errorTitle=name, showErrorMessage=True)
                ws.add_data_validation(dv)
                dv.add(f"{letter(j)}2:{letter(j)}1000")
        ws.freeze_panes = "A2"
        ws.sheet_properties.tabColor = "4472C4"
    wb.save(os.path.join(OUT, "datasheet_TEMPLATE.xlsx"))

    for tab, (csv_name, about, cols) in COLUMNS.items():
        with open(os.path.join(OUT, f"{csv_name}_TEMPLATE.csv"), "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow([c[0] for c in cols])
            w.writerow([c[3] for c in cols])
    print("wrote", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
