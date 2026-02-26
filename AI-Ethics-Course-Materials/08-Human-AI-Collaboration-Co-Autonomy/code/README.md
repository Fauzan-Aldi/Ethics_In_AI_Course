# Code Directory

This directory is organized for reproducible notebook execution, artifact validation, and research-grade human-AI analysis workflows.

## Active notebooks
- `notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb`
  - Canonical research notebook used by the report pipeline.
- `notebooks/human_ai/human_ai_interaction_assignment.ipynb`
  - Assignment-focused notebook with graded tasks.
- `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3.ipynb`
  - Advanced experiment notebook.
- `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3_bundle.ipynb`
  - Compatibility bundle notebook variant.
- `notebooks/human_ai/human_ai_math_foundations_tutorial.ipynb`
  - Deep math walkthrough (thresholding, PAC-Bayes, calibration, OPE).
- `notebooks/human_ai/human_ai_domain_case_studies_lab.ipynb`
  - Multi-domain comparative lab (healthcare, education, elections, autonomy, cybersecurity, hiring/HR, biometric ID, autonomous vehicles).
- `notebooks/human_ai/human_ai_governance_workflows_tutorial.ipynb`
  - Release-gate and compliance workflow tutorial notebook.

## Canonical artifact contract
Canonical notebook outputs are stored under:
- `artifacts/human_ai/canonical/`

Required files include:
- `main_results.csv` and `main_results.tex`
- `gaming_results.csv` and `gaming_results.tex`
- `harm_vs_ctr.png`, `harm_vs_wellbeingauc.png`
- `gamed_harm_vs_ctr.png`, `gamed_harm_vs_wellbeingauc.png`
- `run/human_ai_interaction_paperready_v4.executed.ipynb`

Generated analysis outputs live under:
- `artifacts/human_ai/canonical/analysis/`

Required analysis files:
- `domain_case_studies_summary.csv`
- `metric_worked_examples.csv`
- `threshold_selection_examples.csv`
- `pac_bayes_examples.csv`
- `fairness_worked_examples.csv`
- `fairness_group_metrics.csv`
- `ope_worked_examples.csv`
- `governance_gate_examples.csv`
- `compliance_workflow_examples.csv`
- `domain_governance_checklist.md`

## Toolkit (`src/human_ai_toolkit`)
- `metrics.py` - engagement, harm, calibration, expected-cost metrics
- `thresholds.py` - threshold sweeps and constrained/Neyman-Pearson selection
- `pac_bayes.py` - PAC-Bayes bound helpers
- `case_studies.py` - domain modules and evaluation templates
- `fairness.py` - subgroup fairness metrics and bootstrap confidence intervals
- `ope.py` - IPS/SNIPS/DR off-policy evaluation estimators
- `governance.py` - release gates, escalation routing, and compliance workflow primitives
- `contracts.py` - canonical path and required-artifact contracts

## Tools and tests
- `code/tools/` contains generators and validators:
  - `run_worked_examples.py`
  - `generate_notebook_walkthrough.py`
  - `check_notebook_contract.py`
  - `check_notebook_inventory.py`
  - `check_canonical_artifacts.py`
- `code/tests/` contains unit tests for metrics, thresholds, PAC-Bayes, fairness, governance, OPE, and case-study coverage.

Run tests:
```bash
PYTHONPATH=code/src python3 -m unittest discover -s code/tests -p 'test_*.py'
```

## Requirements
- `requirements/base.txt`
- `requirements/advanced.txt`

## Build entry points
- `make notebook` - execute canonical notebook and regenerate artifacts
- `make code_artifacts` - regenerate analysis outputs and walkthrough docs
- `make code_check` - run notebook/artifact contracts plus all tests
