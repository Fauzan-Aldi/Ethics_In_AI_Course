# Ethics of Data Privacy and Surveillance - Complete Project Package

This repository is now organized as a complete, audit-ready project for accountability in high-impact AI decision systems (HiringAssist case study).

## Folder Structure

```text
07-Ethics-of-Data-Privacy-Surveillance/
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
├── answers/
│   ├── README.md
│   ├── Accountability_Frameworks_AI_Assignment.ipynb
│   ├── Accountability_Frameworks_AI_Assignment_COMPLETED.ipynb
│   └── artifacts/
├── code/
│   ├── README.md
│   ├── requirements.txt
│   ├── Accountability_Frameworks_AI_Assignment.ipynb
│   ├── Accountability_Frameworks_AI_Assignment_COMPLETED.ipynb
│   ├── Accountability_Stress_Testing_Advanced_Notebook*.ipynb
│   └── advanced_audit_artifacts/
├── docs/
│   ├── PROJECT_COMPLETENESS_CHECKLIST.md
│   ├── ARTIFACT_TRACEABILITY_MATRIX.md
│   ├── RUNBOOK.md
│   ├── QUALITY_GATES.md
│   ├── DELIVERABLE_INDEX.md
│   └── ARCHITECTURE.md
├── .github/
│   └── workflows/
│       └── quality.yml
├── .editorconfig
├── report/
│   ├── README.md
│   ├── archive/
│   │   └── legacy_reports/
│   ├── evidence/
│   ├── figures/
│   └── ieee/
│       ├── main.tex
│       ├── README.md
│       └── output/
├── scripts/
│   ├── build_all.sh
│   ├── generate_evidence_manifest.sh
│   ├── validate_project.sh
│   ├── validate_evidence_content.py
│   └── validate_report_completeness.py
├── tmp/
│   └── pdfs/
├── .gitignore
└── Makefile
```

## What Is Complete

- Full evidence pack with no unresolved placeholders in `report/evidence/`.
- IEEE-format report source and compiled PDF in `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`.
- Report completeness gate enforcing a 20+ page IEEE report and required section coverage.
- Cleanly separated legacy drafts in `report/archive/legacy_reports/`.
- Synced and completed `answers/artifacts/` documentation.
- Completed notebook copies in both `code/` and `answers/` for final submission use.
- Evidence integrity layer (`manifest.json` + `manifest.sha256`) with checksum verification.
- Semantic evidence validation gate (`scripts/validate_evidence_content.py`).
- CI workflow for automated quality gates (`.github/workflows/quality.yml`).
- Validation and build scripts for end-to-end reproducibility.
- Clear README files for root, code, answers, and report directories.

## Quick Commands

Build IEEE report:

```bash
make report-ieee
```

Check for unresolved placeholders in documentation files:

```bash
make check-docs
```

Generate evidence integrity manifest:

```bash
make manifest
```

Run full repository validation:

```bash
make validate
```

Run semantic-only evidence checks:

```bash
make validate-content
```

Run report completeness checks only:

```bash
make validate-report
```

Run complete build + validation pipeline:

```bash
make build-all
```

Clean LaTeX build artifacts:

```bash
make report-ieee-clean
```

## Notes

- `code/` contains both template and executed notebooks used during development.
- `answers/` contains submission-style outputs and artifacts.
- `docs/` contains completeness checklists, traceability matrix, and runbook.
- `docs/QUALITY_GATES.md` defines pass/fail requirements.
- `docs/DELIVERABLE_INDEX.md` lists final submission artifacts.
- `docs/ARCHITECTURE.md` documents repository design and flow.
- `scripts/` contains tooling for manifest generation and validation.
- `report/evidence/` is the canonical evidence package used by the IEEE report.
