# Changelog

## 2026-02-26

- Reorganized report structure into `archive/`, `evidence/`, `figures/`, and `ieee/`.
- Completed evidence pack artifacts and resolved unresolved placeholders in canonical docs.
- Added IEEE report source and compiled PDF pipeline.
- Added docs suite: completeness checklist, traceability matrix, runbook.
- Added scripts for manifest generation and project validation.
- Added completed notebook copies for code and answers folders.
- Added integrity manifest (`manifest.json`, `manifest.sha256`).
- Added governance docs: `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`.
- Added semantic evidence validation script and quality-gate documentation.
- Added report completeness validator (`scripts/validate_report_completeness.py`) enforcing 20+ page IEEE report and required section coverage.
- Integrated report completeness checks into Makefile, validation scripts, runbook, and CI quality workflow.
