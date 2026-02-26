# 12-AI-Regulation-Governance

This topic is a complete, reproducible mini project for comparative AI regulation and governance analysis. It combines curated policy datasets with a deterministic pipeline that generates figures, tables, and a canonical IEEE report.

## Scope
- Comparative coverage of the EU AI Act, US federal and state approaches, China measures, and OECD or UNESCO principles
- Risk based governance logic and lifecycle control mapping
- Enforcement posture, conformity pathways, and operational obligations
- Reproducibility and auditability of policy analytics

Source cutoff date used in generated metrics: **February 25, 2026**.

## Clean repository structure
```
.
  README.md
  Makefile
  code/
    pipeline_regulation_governance.py
    AI_Regulation_Governance_Assignment.ipynb
    data/
    outputs/
    archive/
  report/
    AI_Regulation_Governance_Report.tex
    AI_Regulation_Governance_Report.pdf
    references.bib
    archive/
  scripts/
    run_pipeline.sh
    build_report.sh
    check_repo.sh
  tmp/
```

## Quick start
```bash
make setup
make pipeline
make report
make check
```

## Notes
- The pipeline writes deterministic artifacts under `code/outputs/`.
- Legacy safety alignment materials are archived for traceability and are not part of the canonical build.
