# 08-Human-AI-Collaboration-Co-Autonomy

This repository is organized for reproducible notebook execution and report generation while preserving legacy artifacts in structured archives.

## Layout

- `code/notebooks/human_ai/` active notebooks (canonical + supplemental)
- `code/artifacts/human_ai/canonical/` canonical notebook outputs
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

Pipeline order:

1. `make notebook` executes the canonical notebook and synchronizes canonical artifacts.
2. `make report` builds the canonical IEEE PDF.
3. `make check` validates structure, duplicate policy, manifests, and PDF rendering.

## Key outputs

- Executed notebook:
  `code/artifacts/human_ai/canonical/run/human_ai_interaction_paperready_v4.executed.ipynb`
- Canonical IEEE PDF:
  `report/canonical/ieee_human_ai/output/human_ai_interaction_ieee.pdf`
