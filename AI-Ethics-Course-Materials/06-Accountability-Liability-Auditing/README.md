# 06-Accountability-Liability-Auditing

**Topic description:** Auditing ML pipelines, tort law and AI, enforceable accountability.

## Structure
- `code/` – Jupyter notebooks and supporting artifacts for assignments and demos.
- `report/` – LaTeX sources and compiled PDFs.
- `report/ieee/` – IEEE conference-format paper source.
- `output/pdf/` – Generated PDFs (build outputs).
- `tmp/` – Temporary files (PDF renders, intermediate outputs).

## IEEE Report (Conference Format)
Build the IEEE paper and place the final PDF under `output/pdf/AI_Accountability_IEEE.pdf`.

```bash
cd report/ieee
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

If `IEEEtran` is missing, install a full TeX distribution (for example, MacTeX or TeX Live).

To render pages for visual review:

```bash
pdftoppm -png output/pdf/AI_Accountability_IEEE.pdf tmp/pdfs/AI_Accountability_IEEE
```

## Usage
Run notebooks interactively from `code/` and compile/update reports in `report/`.

## Notes
See the repository root README for general course information, build commands, and contribution guidelines.

## Contents

### Code directory
- AI_Accountability_Assignment.ipynb
- AI_Accountability_Solution.ipynb
- artifacts
- sample_artifacts

### Report directory
- AI_Accountability_Best_Report.lof
- AI_Accountability_Best_Report.lot
- AI_Accountability_Best_Report.pdf
- AI_Accountability_Best_Report.tex
- AI_Accountability_Full_Report.lot
- AI_Accountability_Full_Report.pdf
- AI_Accountability_Full_Report.tex
- Accountability Frameworks for AI Systems_ Report.pdf
- Legal and Institutional Accountability Frameworks for AI Systems in Complex ML Pipelines.pdf
- ieee
