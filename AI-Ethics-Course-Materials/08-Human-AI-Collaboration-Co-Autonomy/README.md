# 08-Human-AI-Collaboration-Co-Autonomy

This topic is a large, reproducible research package on human AI interaction using the WellBeingFeed simulation. It evaluates how objectives, interface design, and oversight policy jointly shape engagement, autonomy, safety, and cognitive outcomes.

## What this project covers
- Human in the loop, human on the loop, and no review architectures
- Persuasion mechanics and interface risk (social proof, scarcity, infinite scroll)
- Algorithm objective trade offs (engagement vs well being)
- Cognitive offloading and trust calibration
- Governance requirements: release gates, monitoring, incident response

## Layout
- `code/notebooks/human_ai/` - active notebooks (canonical, assignment, advanced, math tutorial, domain lab, governance tutorial)
- `code/artifacts/human_ai/canonical/` - canonical notebook outputs and analysis
- `code/src/human_ai_toolkit/` - reusable metrics, thresholds, PAC Bayes, fairness, OPE, governance, and case-study modules
- `code/tools/` - notebook and artifact validators and generators
- `code/tests/` - unit tests for metrics and contract checks
- `code/docs/notebooks/` - full notebook cell walkthroughs
- `report/canonical/ieee_human_ai/` - canonical IEEE report source and output
- `report/active/` - long form, ICML style, and generative AI report tracks
- `report/archive/` - archived duplicates and legacy bundles
- `scripts/` - build and validation scripts

## One command pipeline
Run everything:
```bash
make all
```

## Key outputs
- Executed notebook:
  - `code/artifacts/human_ai/canonical/run/human_ai_interaction_paperready_v4.executed.ipynb`
- Expanded analysis artifacts:
  - `code/artifacts/human_ai/canonical/analysis/fairness_worked_examples.csv`
  - `code/artifacts/human_ai/canonical/analysis/ope_worked_examples.csv`
  - `code/artifacts/human_ai/canonical/analysis/governance_gate_examples.csv`
- Canonical IEEE PDF:
  - `report/canonical/ieee_human_ai/output/human_ai_interaction_ieee.pdf`
- Long form report:
  - `report/active/human_ai_longform/human_ai_interaction_full_report.pdf`

## Usage
- See `code/README.md` for notebook and artifact contracts.
- See `report/README.md` for report build instructions.
- See `code/tools/README.md` for validation and artifact generation utilities.
