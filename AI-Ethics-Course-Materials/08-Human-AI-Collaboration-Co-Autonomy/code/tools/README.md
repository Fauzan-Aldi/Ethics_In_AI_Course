# Code Tools

This folder contains executable utilities for code-level reproducibility.

## Commands

```bash
PYTHONPATH=code/src python3 code/tools/run_worked_examples.py
PYTHONPATH=code/src python3 code/tools/generate_notebook_walkthrough.py
PYTHONPATH=code/src python3 code/tools/check_notebook_contract.py
PYTHONPATH=code/src python3 code/tools/check_canonical_artifacts.py
```

## Purpose

- `run_worked_examples.py`: creates quantitative tables and governance checklist under `code/artifacts/human_ai/canonical/analysis/`
- `generate_notebook_walkthrough.py`: creates per-notebook cell walkthrough docs under `code/docs/notebooks/`
- `check_notebook_contract.py`: validates canonical notebook shape and required sections
- `check_canonical_artifacts.py`: validates required canonical + analysis outputs
