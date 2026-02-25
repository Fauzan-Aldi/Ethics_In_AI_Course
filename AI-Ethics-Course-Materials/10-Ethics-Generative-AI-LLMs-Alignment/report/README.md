# Report Folder

This folder contains the final technical report in IEEE format.

## Main files

- `AI_at_Scale_Report.tex`: IEEE-format LaTeX source (`IEEEtran`).
- `AI_at_Scale_Report.pdf`: compiled report artifact.
- `archive/`: older or alternate report exports.

## Build

From repository root:

```bash
make report
```

Or directly:

```bash
cd report
pdflatex -interaction=nonstopmode -halt-on-error AI_at_Scale_Report.tex
pdflatex -interaction=nonstopmode -halt-on-error AI_at_Scale_Report.tex
```

## Figure linkage

The report uses:

```tex
\graphicspath{{../code/outputs/figures/}}
```

Keep the figures in that location for consistent builds.
