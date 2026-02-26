# Scripts

Utility scripts for reproducibility and report QA.

## Scripts
- `build_report.sh`: Build the IEEE report PDF using `pdflatex`.
- `check_repo.sh`: Validate repository structure, required outputs, and page count.
- `run_notebook.sh`: Execute the notebook and regenerate figures/tables.
- `execute_notebook.py`: Python fallback executor for notebook cells.
- `generate_appendix_tables.py`: Build large appendix tables for the 50+ page target.
- `render_pdf.sh`: Render the report PDF to PNGs for visual inspection.

## Usage
From repository root:

```bash
make notebook
make report
make render
make check
```
