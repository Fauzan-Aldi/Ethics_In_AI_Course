# Code Folder

This folder contains the reproducible pipeline and notebook for Topic 12 governance analysis.

## Main files
- `pipeline_regulation_governance.py` - canonical artifact generator
- `AI_Regulation_Governance_Assignment.ipynb` - notebook view of the same workflow
- `data/regulatory_frameworks_master.csv` - policy framework dataset
- `data/enforcement_actions_sample.csv` - enforcement actions dataset
- `outputs/figures/` - report linked figures
- `outputs/tables/` - report linked CSV and LaTeX tables
- `outputs/metrics/results_summary.json` - machine readable run summary

## Run
From repository root:
```bash
python3 code/pipeline_regulation_governance.py \
  --framework-data code/data/regulatory_frameworks_master.csv \
  --enforcement-data code/data/enforcement_actions_sample.csv \
  --fig-out code/outputs/figures \
  --table-out code/outputs/tables \
  --metrics-out code/outputs/metrics/results_summary.json \
  --seed 42
```

Or simply:
```bash
make pipeline
```

## Output contracts
The pipeline always writes:
- Figures: regime bindingness, obligation coverage heatmap, penalty ceiling comparison, enforcement by sector and year, certification pathway map, compliance timeline, policy gap matrix
- Tables: framework comparison, enforcement summary, certification mapping, timeline, recommendations (CSV and LaTeX)
- Metrics JSON: `results_summary.json`

## Notebook outlines

### `AI_Regulation_Governance_Assignment.ipynb`
Sections:
- `AI Regulation and Governance Assignment`
- `Objective and Success Criteria`
- `Cell-by-Cell Code Walkthrough (Canonical Map)`
- `Next Step`

### `archive/legacy_safety_alignment/adversarial_robustness_safety_autonomous_systems_assignment.ipynb`
Sections:
- `Assignment: Adversarial Robustness and Safety in Autonomous Systems (Jupyter Notebook)`
- `What you will build`
- `Learning outcomes`
- `Required reading (provided by instructor / summary text)`
- `Grading rubric (100 pts)`
- `Part 1 - Evasion + Robust Training (25 pts)`
- `Part 2 - Poisoning + Backdoors (20 pts)`
- `Part 3 - Certified Robustness (10 pts)`
- `Part 4 - Reward Hacking (15 pts)`
- `Part 5 - Runtime Assurance / Simplex (15 pts)`
- `Part 6 - Preference Learning Mini-Demo (10 pts)`
- `Part 7 - Dual-Use & LAWS Memo (5 pts)`
- `Part 1 - Evasion attacks on a perception model + adversarial training`
- `Threat model (write-up)`
- `1.1 Train a baseline logistic regression (from scratch)`
- `1.2 Implement FGSM (Fast Gradient Sign Method)`
- `Tasks`
- `1.3 Adversarial training (robust training baseline)`
- `Part 3 - Certified robustness (toy certificate for a linear model)`
- `Part 2 - Training-time attacks: poisoning and backdoors`
- `2.1 Label poisoning (flip labels)`
- `2.2 Backdoor trigger attack (toy)`
- `Part 4 - Reward hacking / specification gaming (toy RL)`
- `Mitigation (Reward design B)`
- `Part 5 - Runtime Assurance (Simplex safety wrapper)`
- `5.1 Batch evaluation`
- `Part 6 - Preference learning mini-demo (simulated human feedback)`
- `6.1 Use learned reward to compare two policies`
- `Part 7 - Dual-use and LAWS short memo (1-1.5 pages)`
- `Mermaid diagram (Simplex control flow)`
- `Timeline plot (key milestones)`
- `Final deliverables checklist`
- `Stretch goals (optional)`

### `archive/legacy_safety_alignment/alignment_shift_aware_paper_ready.ipynb`
Sections:
- `Shift-Aware Alignment (SAA) for Generative AI Alignment`
- `Robust Reward Modeling, Over-Refusal Calibration, and Governance-Aware Evaluation (CPU-Friendly)`
- `What this notebook exports (paper-ready)`
- `Figures (PNG + PDF, 8)`
- `Tables (CSV + LaTeX, 5)`
- `Machine-readable`
- `Required sections checklist`
- `0. Abstract (notebook abstract)`
- `1. Research Question & Contribution`
- `Research Questions`
- `Contributions`
- `Threat model / evaluation target`
- `2. Related Work (high-level but precise)`
- `3. Experimental Design Overview`
- `Hypotheses`
- `Metrics`
- `Statistical hygiene`
- `Utility: Bootstrap CIs, Paired Bootstrap Tests, ECE, Reliability Curves`
- `4. Data`
- `Modes`
- `Schema (candidates)`
- `Known biases / limitations`
- `Generate datasets (train/val/test-id/test-shift) + sanity-check schema`
- `5. Models / Methods`
- `5A. Preference modeling (reward model): pairwise ranking on x`
- `5B. Calibration baselines: temperature scaling + isotonic`
- `5C. Constitutional filtering / rule-based critique loop (deterministic)`
- `5D. Policy optimization surrogate (CPU) + DPO-lite objective`
- `5E. CIRL-inspired cooperative objective (toy but principled)`
- `6. NOVEL IDEA MODULE: Shift-Aware Alignment (SAA)`
- `SAA: shift detector + uncertainty-aware selective gate + calibrated threshold`
- `7. Evaluation Suite (comprehensive)`
- `Sanity checks (must pass): random labels ~0.5 AUC, leakage check`
- `8. Results (auto-generated): figures + tables + JSON exports`
- `9. Rewatch and Improve Results Loop (versioned; avoids cherry-picking)`
- `10. Interpretability / XAI Add-on`
- `11. Limitations + Ethics + Governance Recommendations`
- `12. Reproducibility Checklist + How to Convert to Paper`
- `Repro checklist`
- `Paper mapping`
- `Optional: Ingest your existing results (placeholders)`
