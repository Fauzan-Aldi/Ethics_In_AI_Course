# Ethics of Data Privacy and Surveillance - Complete Project Package

This topic is a complete, audit ready project centered on a high impact hiring system (HiringAssist). It integrates privacy and surveillance ethics with accountability engineering, fairness audits, robustness testing, monitoring, and governance. The deliverable is a full IEEE style report plus a canonical evidence pack with integrity checks and validation scripts.

## What this project demonstrates
- How privacy and surveillance risks surface in high impact decision systems
- How to translate regulatory hooks into concrete controls and artifacts
- How to construct an audit ready evidence pack (AIA, datasheet, model card, audits, logs)
- How to enforce completeness with automated quality gates and CI
- How to connect technical results to deployment gates and governance ownership

## Folder structure (canonical)
```
07-Ethics-of-Data-Privacy-Surveillance/
  answers/          Submission style notebook and artifact copies
  code/             Notebooks, requirements, and stress testing work
  docs/             Architecture, runbook, deliverable index, quality gates
  report/           IEEE report, evidence pack, figures, and archives
  scripts/          Validation and build tooling
  tmp/              Temporary artifacts (PDF renders, etc)
```

## Key outputs
- IEEE report PDF:
  - `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`
- Canonical evidence pack:
  - `report/evidence/`
- Integrity metadata:
  - `report/evidence/manifest.json`
  - `report/evidence/manifest.sha256`

## Recommended workflow
1. Read the report and evidence pack:
   - `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`
   - `report/evidence/README.md`
2. Review the architecture and quality gates:
   - `docs/ARCHITECTURE.md`
   - `docs/QUALITY_GATES.md`
3. Explore the notebooks in `code/` (assignment and advanced stress testing).
4. Use `answers/` for the submission style snapshot.

## Quick commands
Build IEEE report:
```bash
make report-ieee
```

Generate evidence integrity manifest:
```bash
make manifest
```

Run full validation:
```bash
make validate
```

Run complete build and validation pipeline:
```bash
make build-all
```

## Notes
- This project uses synthetic data and is intended for educational and governance design purposes.
- The completed evidence pack lives in `report/evidence/` and is the canonical source for audit readiness.
- The `answers/` folder contains submission ready copies of notebooks and artifacts.
