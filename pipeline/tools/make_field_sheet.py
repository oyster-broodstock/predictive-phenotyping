#!/usr/bin/env python3
"""Print docs/field_sheet/resazurin_field_sheet.html to docs/resazurin_field_sheet.pdf (US Letter, 2 pages).

    python3 pipeline/tools/make_field_sheet.py

Needs Python's playwright with Chromium (pip install playwright && playwright install chromium).
Edit the HTML, then re-run this.
"""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, "..", "..", "docs"))
src = os.path.join(DOCS, "field_sheet", "resazurin_field_sheet.html")
out = os.path.join(DOCS, "resazurin_field_sheet.pdf")
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    page.goto("file://" + src)
    page.pdf(path=out, format="Letter", print_background=True, prefer_css_page_size=True)
    b.close()
print("wrote", out)
