# Code Tools

This folder contains utilities for reproducibility, artifact generation, and contract checks.

## Tools
- `run_worked_examples.py`
  - Generates quantitative worked examples and governance checklists.
  - Writes outputs to `code/artifacts/human_ai/canonical/analysis/`.
- `generate_notebook_walkthrough.py`
  - Creates per notebook cell walkthrough docs.
  - Writes markdown files under `code/docs/notebooks/`.
- `check_notebook_contract.py`
  - Validates the canonical notebook structure and required sections.
- `check_notebook_inventory.py`
  - Enforces the full active notebook portfolio and minimum per-notebook structure.
- `check_canonical_artifacts.py`
  - Verifies that required artifact files exist and are consistent.

## Example commands
```bash
PYTHONPATH=code/src python3 code/tools/run_worked_examples.py
PYTHONPATH=code/src python3 code/tools/generate_notebook_walkthrough.py
PYTHONPATH=code/src python3 code/tools/check_notebook_contract.py
PYTHONPATH=code/src python3 code/tools/check_notebook_inventory.py
PYTHONPATH=code/src python3 code/tools/check_canonical_artifacts.py
```

## When to run
- After modifying notebooks: run `check_notebook_contract.py`, `check_notebook_inventory.py`, and regenerate walkthroughs.
- After regenerating outputs: run `check_canonical_artifacts.py` to confirm the contract.
- Before report builds: run worked examples to ensure tables and figures are current.
