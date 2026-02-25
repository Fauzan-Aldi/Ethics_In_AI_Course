# Ethics of Data Privacy and Surveillance - Complete Project Package

This repository is now organized as a complete, audit-ready project for accountability in high-impact AI decision systems (HiringAssist case study).

## Folder Structure

```text
07-Ethics-of-Data-Privacy-Surveillance/
├── answers/
│   ├── README.md
│   ├── Accountability_Frameworks_AI_Assignment.ipynb
│   └── artifacts/
├── code/
│   ├── README.md
│   ├── requirements.txt
│   ├── Accountability_Frameworks_AI_Assignment.ipynb
│   ├── Accountability_Stress_Testing_Advanced_Notebook*.ipynb
│   └── advanced_audit_artifacts/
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
├── tmp/
│   └── pdfs/
├── .gitignore
└── Makefile
```

## What Is Complete

- Full evidence pack with no unresolved placeholders in `report/evidence/`.
- IEEE-format report source and compiled PDF in `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`.
- Cleanly separated legacy drafts in `report/archive/legacy_reports/`.
- Synced and completed `answers/artifacts/` documentation.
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

Clean LaTeX build artifacts:

```bash
make report-ieee-clean
```

## Notes

- `code/` contains both template and executed notebooks used during development.
- `answers/` contains submission-style outputs and artifacts.
- `report/evidence/` is the canonical evidence package used by the IEEE report.
