# 08-Human-AI-Collaboration-Co-Autonomy

This repository is organized for reproducible notebook execution and report generation while preserving legacy artifacts in structured archives.

## Layout

- `code/notebooks/human_ai/` active notebooks (canonical + supplemental)
- `code/artifacts/human_ai/canonical/` canonical notebook outputs
- `code/src/human_ai_toolkit/` reusable evaluation + thresholding + PAC-Bayes + case-study modules
- `code/tools/` notebook/artifact validators and reproducibility generators
- `code/tests/` unit tests for code-level contracts
- `code/docs/notebooks/` full notebook cell walkthroughs for learning
- `code/requirements/` dependency files
- `code/archive/` archived duplicates and legacy bundles with manifest
- `report/canonical/ieee_human_ai/` canonical IEEE report source/build/output
- `report/active/` active long-form, ICML-style, and generative report tracks
- `report/archive/` archived duplicates and legacy bundles with manifest
- `scripts/` build and validation scripts

## One-command pipeline

Run everything:

```bash
make all
```

Optional override for notebook timeout (seconds):

```bash
NB_TIMEOUT_SECONDS=600 make notebook
```

Build only code-generated analysis and walkthroughs:

```bash
make code_artifacts
```

Pipeline order:

1. `make notebook` executes the canonical notebook, synchronizes canonical artifacts, generates quantitative worked examples, and regenerates notebook cell walkthrough docs.
2. `make report` builds the canonical IEEE PDF.
3. `make check` validates structure, duplicate policy, manifests, PDF rendering, notebook/artifact contracts, and code unit tests.

Run only code checks:

```bash
make code_check
```

## Key outputs

- Executed notebook:
  `code/artifacts/human_ai/canonical/run/human_ai_interaction_paperready_v4.executed.ipynb`
- Code analysis outputs:
  `code/artifacts/human_ai/canonical/analysis/`
- Canonical IEEE PDF:
  `report/canonical/ieee_human_ai/output/human_ai_interaction_ieee.pdf`
