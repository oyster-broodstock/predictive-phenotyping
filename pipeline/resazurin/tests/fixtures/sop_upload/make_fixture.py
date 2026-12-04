#!/usr/bin/env python3
"""Make datasheet_C1-VIMS-soptest.xlsx for test_sop_upload.Rmd, by filling in docs/templates/datasheet_TEMPLATE.xlsx.

Three 12-well plates started 2026-11-11: P01 and P02 at 36 C, P03 at 24 C. Column 1 = 3 blanks, columns 2-4 = 9 oysters.
"""
import os
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
wb = load_workbook(os.path.join(HERE, "..", "..", "..", "..", "..", "docs", "templates", "datasheet_TEMPLATE.xlsx"))


def put(tab, rows):
    ws = wb[tab]
    cols = [c.value for c in ws[1]]
    for i, r in enumerate(rows, start=2):
        for k, v in r.items():
            ws.cell(row=i, column=cols.index(k) + 1, value=v)


date = "20261111"
shared = dict(date=date, temperature_c=36, life_stage="juvenile", species="CVIR", container="plate", sop_version="0.1",
              operator="ASH", resazurin_lot="MKCT1234", stock_id="STK-2026-01", solution_batch_id="WS-20261110-A",
              solution_prep_date="2026-11-10", salinity_ppt=24, solution_temp_c=4.5, dmso_lot="SHBQ5678",
              antibiotic_lot="2512345", volume_ul=1000, read_protocol="OysterCAP_Resazurin_v1", excitation_nm=530,
              emission_nm=590, excitation_bandwidth_nm=20, emission_bandwidth_nm=20, gain=50, incubator_id="INC-2",
              logger_id="HOBO-07", randomized_families="Y", randomized_loading="Y", randomized_positions="Y",
              fill_start="09:05", fill_end="09:12", sop_deviations="none", signed_off_by="HS")
# one row for every plate of the day, then P03 overrides the temperature and incubator
put("Runs", [shared, dict(date=date, plate="P03", temperature_c=24, incubator_id="INC-1")])

wells, sizes, temps, surv = [], [], [], []
k = 0
for p in ["P01", "P02", "P03"]:
    for row in "ABC":
        for col in range(1, 5):
            well = f"{row}{col}"
            if col == 1:
                wells.append(dict(date=date, plate=p, well=well, well_type="blank"))
                continue
            k += 1
            fam = f"F0{'ABC'.index(row) + 1}"
            w = dict(date=date, plate=p, well=well, well_type="sample", family_id=fam,
                     treatment="primed" if col % 2 == 0 else "control", tank=f"T{col}")
            if p == "P03" and well == "A4":
                w.update(exclude="Y", exclude_reason="spilled at T2")
            wells.append(w)
            sizes.append(dict(date=date, plate=p, well=well, shell_area_mm2=round(300 + 10 * k, 1),
                              image_file=f"{date}_{p}_{well}.jpg", feret_mm=round(20 + k / 5, 1)))
            surv.append(dict(date=date, plate=p, well=well, timepoint_h=4, check_time="13:20",
                             dead=1 if (p, well) == ("P01", "B3") else 0,
                             damaged="Y" if (p, well) == ("P02", "C4") else None))
    for i in range(9):
        t = i / 2
        if p == "P03" and t == 4:
            continue        # no temperature at the last read of P03 -> a warning
        target = 24 if p == "P03" else 36
        temps.append(dict(date=date, plate=p, timepoint_h=t, time_out=None, read_time=None, well="A1",
                          temperature_c=target - 0.4, operator="ASH"))
put("Wells", wells)
put("Sizes", sizes)
put("Temperatures", temps)
put("Survival", surv)
wb.save(os.path.join(HERE, "datasheet_C1-VIMS-soptest.xlsx"))
print("ok")
