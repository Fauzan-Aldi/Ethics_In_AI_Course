# Report Directory

This folder contains the canonical IEEE report and additional active report tracks.

## Canonical IEEE report
- Source: `canonical/ieee_human_ai/main.tex`
- Figures: `canonical/ieee_human_ai/figures/`
- Bibliography: `canonical/ieee_human_ai/references.bib`
- Output: `canonical/ieee_human_ai/output/human_ai_interaction_ieee.pdf`

Build command:
```bash
make report
```

## Active report tracks
- `active/human_ai_longform/` - long form narrative report
- `active/icml_a2sb_lite/` - ICML style paper sources and tables
- `active/generative_ai/` - generative alignment report variants and assets
- `active/external_reference_pdfs/` - external PDFs kept active

## Archive
- `archive/duplicates/` - deduplicated legacy files
- `archive/legacy_bundles/` - original bundle directories
- `archive/manifest.csv` - full move manifest

## Notebook outlines

### `archive/duplicates/Human_AI_Interaction_PaperReady_v4.ipynb`
Sections:
- `Conference-Grade Human-AI Interaction Research Notebook (Advanced)`
- `Table of Contents`
- `1) Setup & Reproducibility`
- `2) Environment: Longitudinal Human Model`
- `3) Metrics: Engagement, Harm, Well-being, Autonomy, Fairness`
- `4) Policies: Baselines + Proposed A2SB (Novel Idea)`
- `4.1 Generate logged data for learning models`
- `4.2 Fit outcome models (reward + harm + autonomy proxies)`
- `5) Causal Off-Policy Evaluation (IPS/DR)`
- `5.1 Define an evaluation policy and compute OPE estimates`
- `5.2 Validate OPE against online ground truth`
- `6) Safe Contextual Bandits & Constraint Satisfaction (A2SB core)`
- `6.1 Online learning experiment (fast default)`
- `7) Sequential Experimentation & Always-Valid Inference`
- `8) Human-in-the-Loop Auditing + Active Review`
- `9) Robustness to Gaming & Adversarial Content`
- `10) Privacy: DP Logging vs Utility`
- `11) Interpretability & Debugging`
- `12) Ablations, Stress Tests, and "Reviewer-Style" Checks`
- `13) Paper-Ready Outputs (LaTeX tables + figures)`
- `14) Unit Tests / Sanity Checks`
- `Next steps to make this "paper-grade"`
- `15) OPE Diagnostics: Overlap, Weight Explosion, and Effective Sample Size`
- `16) Doubly Robust with Explicit Action Expectations (Better DR)`
- `17) Fairness-Constrained Variant: A2SB-F (Worst-Group Harm Constraint)`
- `18) Drift / Distribution Shift Detection`
- `19) Selective Prediction: Abstain/Defer When Uncertain`
- `20) CUPED (Variance Reduction) for Experiments`
- `21) "Paper Framing": Candidate Contributions and How to Sell the Novelty`
- `22) Hyperparameter Sweeps (Fast Grid) for "Best Results"`
- `23) Ablation Study Template (What reviewers expect)`
- `Paper-Ready Results Refresh (ICML-style)`
