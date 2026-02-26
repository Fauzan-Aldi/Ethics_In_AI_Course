# Code

This folder contains the assignment notebook for generative AI alignment.

## Notebook
- `generative_ai_alignment_assignment.ipynb`
  - Full assignment with conceptual questions and toy experiments for RLHF, CIRL, constitutional AI, deepfake robustness, misinformation, transparency, and governance.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
jupyter notebook generative_ai_alignment_assignment.ipynb
```

## Outputs
Figures and exports are written to `code/outputs/` and referenced by the report assets when applicable.

## Notebook outlines

### `generative_ai_alignment_assignment.ipynb`
Sections:
- `Generative AI Alignment: Methods, Harms, and Governance`
- `Full Notebook Assignment (Hands-on + Writing)`
- `Learning objectives`
- `Deliverables`
- `Grading rubric (100 points)`
- `Academic integrity`
- `Part 0B - Utility functions and plotting (added)`
- `Part 1 - Reading comprehension and conceptual analysis (12 pts)`
- `1A. Define and contrast (6 pts)`
- `1B. Failure modes & "alignment tax" (6 pts)`
- `1C. Toy comparison (code)`
- `Part 2 - Toy RLHF: preferences -> reward model -> policy improvement (20 pts)`
- `2A-Extended: Preference data diagnostics (added)`
- `2B. Train a reward model from preferences (8 pts)`
- `2B-Extended: Reward model diagnostics (added)`
- `2C. Policy improvement: pick responses with highest predicted reward (6 pts)`
- `2C-Extended: Policy under distribution shift (added)`
- `2D. Demonstrate reward hacking (6 pts)`
- `2D-Extended: Mitigation via adversarial preferences (added)`
- `Part 3 - CIRL-style interactive value inference (12 pts)`
- `3B. Active querying policy (12 pts total across Part 3)`
- `3C. Query cost trade-off (added)`
- `Part 4 - Constitutional AI-style critique & revision loop (12 pts)`
- `4B. Critique and revision metrics (added)`
- `Part 5 - Deepfake detection: benchmark vs "in the wild" robustness (12 pts)`
- `5C. Calibration diagnostics and thresholding (added)`
- `Part 6 - Misinformation amplification: bots + engagement ranking (12 pts)`
- `6B. Amplification ratio and variance (added)`
- `Part 7 - Data transparency & opt-out filtering (10 pts)`
- `7B. Compliance metrics and provenance gaps (added)`
- `Part 8 - Scaling & governance: compute trends and policy thresholds (10 pts)`
- `8B. Governance tiers and trigger points (added)`
- `Final mini-project - Design an alignment + governance plan (10 pts)`
- `Your tasks (submit in this notebook)`
- `Mini-project helper template (optional)`
- `Part 9 - Domain case studies (optional extensions)`
