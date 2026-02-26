# Project Completeness Checklist

This checklist defines what "complete" means for this repository.

## 1. Structure Completeness

- [x] `answers/` contains submission notebook and artifacts.
- [x] `code/` contains templates, executable notebooks, and advanced audit outputs.
- [x] `report/evidence/` contains canonical evidence pack.
- [x] `report/ieee/` contains IEEE source and compiled PDF.
- [x] `report/archive/legacy_reports/` preserves historical report drafts.
- [x] `docs/` contains runbook and traceability documentation.
- [x] `scripts/` contains generation and validation tooling.

## 2. Evidence Completeness

- [x] Impact assessment (AIA + FRIA addendum)
- [x] Datasheet
- [x] Model card
- [x] Evaluation report
- [x] Bias audit
- [x] Robustness report
- [x] Monitoring report
- [x] Incident report
- [x] Compliance mapping
- [x] Governance RACI
- [x] Audit plan
- [x] Model registry
- [x] Logging schema and sample logs

## 3. Report Completeness

- [x] IEEE-format LaTeX source (`IEEEtran` class)
- [x] Compilable PDF output
- [x] Minimum report length enforced (>= 50 pages)
- [x] Referenced figures included
- [x] References section included

## 4. Integrity and Validation

- [x] Evidence manifest (`manifest.json`)
- [x] Evidence checksums (`manifest.sha256`)
- [x] JSON schema-level syntax checks pass (`jq empty`)
- [x] Placeholder scan passes for docs and artifacts
- [x] Full validation script provided (`scripts/validate_project.sh`)
- [x] Semantic evidence validation script provided (`scripts/validate_evidence_content.py`)
- [x] Report completeness validator provided (`scripts/validate_report_completeness.py`)

## 5. Notebook Completeness

- [x] Template notebooks preserved for instructional use.
- [x] Completed notebook copies generated without unresolved placeholders.
- [x] Completed copies placed in both `code/` and `answers/`.

## 6. Operational Run Commands

- Build report: `make report-ieee`
- Generate manifest: `make manifest`
- Validate project: `make validate`
- Validate report completeness: `make validate-report`
- Run full pipeline: `make build-all`
- CI workflow: `.github/workflows/quality.yml`
