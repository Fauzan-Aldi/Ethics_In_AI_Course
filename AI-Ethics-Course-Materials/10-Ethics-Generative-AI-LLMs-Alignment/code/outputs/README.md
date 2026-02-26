# Outputs

Generated figures and tables used by the report.

## Figures
- Stored in `code/outputs/figures/`.
- All figures are referenced by the IEEE report via `\graphicspath`.

## Tables
- Stored in `code/outputs/tables/`.
- Tables are exported as LaTeX fragments and included with `\input{}`.

## Regeneration
Run:

```bash
make notebook
```

This will recreate figures and tables deterministically.
