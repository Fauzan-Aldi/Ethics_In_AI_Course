# Report Folder

This folder contains the IEEE-style report and modular section files.

## Main files

- `AI_at_Scale_Report.tex`: main LaTeX entrypoint that `\input{}`s section files.
- `sections/`: modular section and appendix files.
- `AI_at_Scale_Report.pdf`: compiled report artifact.
- `archive/`: older or alternate report exports.

## Build

From repository root:

```bash
make report
```

To render the PDF as PNGs for visual QA:

```bash
make render
```

## Structure

Sections are defined in `report/sections/` and included by the main TeX file. Figures are loaded from `code/outputs/figures/` and tables from `code/outputs/tables/`.

## Page target

The report is intended to be 50+ pages in IEEE conference format. The page count is driven by extended appendices (scenario runs, policy catalog, alignment eval catalog, and literature matrix) and enforced by `scripts/check_repo.sh`.
