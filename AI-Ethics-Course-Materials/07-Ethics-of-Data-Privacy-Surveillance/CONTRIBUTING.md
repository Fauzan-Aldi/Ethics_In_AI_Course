# Contributing

## Scope

This repository is a course project package for AI accountability and ethics workflows. Contributions should preserve reproducibility, traceability, and auditability.

## Contribution Rules

1. Keep `report/evidence/` as the canonical source for final evidence artifacts.
2. Preserve template notebooks; place finalized versions in `*_COMPLETED.ipynb` files.
3. Update `report/evidence/manifest.json` and `manifest.sha256` when evidence files change.
4. Run all quality gates before submitting changes:
   - `make check-docs`
   - `make manifest`
   - `make validate`
5. If report content changes, rebuild IEEE output:
   - `make report-ieee`

## Commit Guidelines

- Use small, focused commits.
- Include updated docs when structure or process changes.
- Do not remove legacy report archives unless explicitly requested.
