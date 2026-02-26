# Outputs

This directory stores generated artifacts consumed by the report.

## Figures
- `code/outputs/figures/` contains report ready PNGs created by the notebook.
- The report includes them via LaTeX `\graphicspath`.
- Extended outputs are prefixed by section letters (A–M) to keep alignment with the notebook.

## Tables
If tables are produced by the notebook or scripts, they should be placed in `code/outputs/tables/` and included with LaTeX `\input{}`.
Extended indices and governance tables are exported from Parts J–M of the notebook.

## Regeneration
Run:
```bash
make notebook
```

This reruns the notebook pipeline and recreates all figures and tables deterministically.
