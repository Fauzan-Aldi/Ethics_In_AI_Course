# Scripts

Utility scripts for reproducibility and report QA.

## Scripts
- `build_report.sh` - build the IEEE report PDF using `pdflatex`
- `check_repo.sh` - validate repository structure and required outputs
- `run_notebook.sh` - execute the notebook and regenerate figures
- `execute_notebook.py` - Python fallback executor for notebook cells
- `generate_appendix_tables.py` - generate large appendix tables for extended reports
- `render_pdf.sh` - render the report PDF to PNGs for visual inspection

## Typical usage
From repository root:
```bash
make notebook
make report
make render
make check
```
