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

## Notebook outlines

### `archive/duplicates/Human_AI_Interaction_PaperReady_v4 (1).ipynb`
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

### `artifacts/human_ai/canonical/run/human_ai_interaction_paperready_v4.executed.ipynb`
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

### `notebooks/human_ai/human_ai_domain_case_studies_lab.ipynb`
Sections:
- `Experiment: Human-AI Domain Case Studies Lab`
- `Plan`
- `Domain Ranking by Multi-Criteria Score`
- `Fairness Stress Example (Synthetic Group Split)`
- `Governance Gate Simulation by Domain`
- `Results`
- `Next steps`

### `notebooks/human_ai/human_ai_governance_workflows_tutorial.ipynb`
Sections:
- `Tutorial: Human-AI Governance Workflows`
- `Outline`
- `Step 1 - Release Gate Decisions`
- `Step 2 - Escalation Routing Matrix`
- `Step 3 - Incident Severity Calculator`
- `Step 4 - Compliance Workflow Artifact`
- `Exercises`

### `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3.ipynb`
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

### `notebooks/human_ai/human_ai_interaction_advanced_conferencegrade_v3_bundle.ipynb`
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

### `notebooks/human_ai/human_ai_interaction_assignment.ipynb`
Sections:
- `Assignment (Jupyter Notebook)`
- `Cognitive, Behavioral, and Societal Dynamics of Human-AI Interaction`
- `Learning objectives`
- `Deliverables`
- `Grading rubric (100 points)`
- `0.1 Generate synthetic data (do not edit unless you want)`
- `0.2 Quick sanity checks`
- `Part 1 - Human-in-the-Loop (HITL) Architectures (15 pts)`
- `1.1 Prepare a session-level dataset`
- `1.2 Simulate oversight layers (YOU implement core functions)`
- `Task 1A (code): implement`
- `1.3 Compare trade-offs (plots + table)`
- `Task 1B (analysis):`
- `Write-up 1 (short, ~150-250 words)`
- `Part 2 - Algorithmic Persuasion & A/B Testing (20 pts)`
- `2.1 Create analysis dataset`
- `2.2 Task 2A: A/B estimates with confidence intervals`
- `2.3 Task 2B: Heterogeneous effects (personalization vs manipulation)`
- `Write-up 2 (short, ~200-300 words)`
- `Part 3 - Addictive Feedback Loops & Engagement Dynamics (20 pts)`
- `3.1 Session length and binge metrics`
- `3.2 Task 3A: Retention curve (step-level)`
- `3.3 Task 3B: "Stopping hazard" model`
- `Write-up 3 (short, ~200-300 words)`
- `Part 4 - Cognitive Offloading & Mediation (15 pts)`
- `4.1 Explore relationships`
- `4.2 Task 4A: Mediation analysis (simple, notebook-friendly)`
- `Write-up 4 (short, ~150-250 words)`
- `Part 5 - Participatory Design & Stakeholder Evidence (15 pts)`
- `5.1 Explore the feedback`
- `5.2 Task 5A: Theme extraction (TF-IDF + clustering)`
- `5.3 Task 5B: Co-design plan and requirements`
- `Write-up 5`
- `Part 6 - Ethics/Legal Framing + Mitigation Plan (15 pts)`
- `6.1 Task 6A: Manipulation risk score (simple, transparent)`
- `6.2 Task 6B: Mitigation plan (table)`
- `Write-up 6`
- `Executive Summary`
- `Final - Executive Summary (Required)`
- `Executive Summary ( 300 words)`
- `Appendix - Optional extension ideas (Bonus)`

### `notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb`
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

### `notebooks/human_ai/human_ai_math_foundations_tutorial.ipynb`
Sections:
- `Tutorial: Human-AI Math Foundations`
- `Outline`
- `Step 1 - Threshold Selection Fundamentals`
- `Step 2 - Neyman-Pearson Constraint`
- `Step 3 - PAC-Bayes Worked Examples`
- `Step 4 - Calibration Checks and Bounds`
- `Step 5 - OPE Estimator Comparison`
- `Exercises`
