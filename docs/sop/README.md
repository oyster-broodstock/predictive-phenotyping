# SOPs

The project's standard operating procedures, kept and revised here on GitHub so every change is reviewed, dated and visible to all nodes.

| SOP | Version | Status |
|---|---|---|
| [Resazurin metabolic assay](resazurin_SOP.md) | 0.1.2 (4 Dec 2026) | Draft for workgroup revision |

[← Back to the main page](../../README.md)

## How to revise an SOP

Changes go through a pull request, like data uploads, so the R&D workgroup can comment line by line before they are accepted.

1. Open the SOP file (e.g. [`resazurin_SOP.md`](resazurin_SOP.md)) and click the pencil ✎ (**Edit this file**).
2. Make the change. Markdown is plain text: `## ` starts a section, `- ` a bullet, `**bold**`, and tables are rows of `|` cells. The **Preview** tab shows how it will look.
3. Add a row to the **Revision history** table at the end: the new version (e.g. `0.2`), the date and what changed.
4. **Commit changes…** → **Create a new branch** named `sop/resazurin-<what>` (e.g. `sop/resazurin-assay-temperature`) → **Propose changes** → **Create pull request**. Post the link in Slack.
5. Workgroup members comment on the pull request (in **Files changed**, click a line to comment on it). Push more edits to the same branch until it's agreed; the R&D lead approves and merges.

Desktop or terminal users can edit the file in any text editor on a branch, as for an upload ([upload guide §5](../upload_guide.md#5-upload-pick-your-way)).

**Versions.** Use `0.x` while the SOP is a draft and `1.0` for the first approved version. The version goes in the header line (**Version:**), the revision history and the datasheet's `sop_version` column, so every run records which version it followed. Git keeps every earlier version: on GitHub, **History** (top right of the file) shows each change and who made it.

**When a change affects the data**, update in the same pull request (or tell the data manager): the [datasheet template](../templates/datasheet_TEMPLATE.xlsx) and its column list in `pipeline/tools/make_templates.py`, the [field sheet](../field_sheet/resazurin_field_sheet.html) (rebuild the PDF with `pipeline/tools/make_field_sheet.py`), the [assay preparation checklist](../assay_preparation.md), and the pipeline if the analysis changes (SOP §13). Section numbers (§) are referred to in those pages, so keep them stable where you can.

**Printing or sharing a copy:** on the SOP's page, use your browser's **Print → Save as PDF**, or ask the data manager for a Word copy (`pandoc resazurin_SOP.md -o resazurin_SOP.docx`).
