# Code

This folder contains the explainability assignment notebook and two advanced research notebooks.

## Notebooks
- `xai_epistemic_foundations_assignment.ipynb`
  - Full assignment workflow with SHAP, LIME, stability checks, and figure exports.
- `xai_epistemic_foundations_advanced_research_notebook.ipynb`
  - Advanced modules: conformal explanation sets, attribution drift, integrated gradients, causal ground truth sandbox.
- `xai_epistemic_foundations_ultra_advanced_notebook_v2.ipynb`
  - Extended version with additional research experiments.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.lock.txt` captures a full `pip freeze` snapshot for reproducibility.

## Run
```bash
jupyter lab
```

## Figure export
The assignment notebook writes all report figures to:
```
../report/figs
```
Run the final figure export cell to regenerate all plots used by the IEEE report.

## Notebook outlines

### `xai_epistemic_foundations_advanced_research_notebook.ipynb`
Sections:
- `Epistemic Foundations of Explainability (XAI) - Advanced Research Notebook`
- `Notebook roadmap`
- `How to use`
- `0.1 Experiment harness`
- `1. Datasets`
- `1.1 Quick sanity checks and baselines`
- `2. Explanation methods (implemented locally)`
- `2.4 Utilities`
- `3. Local explanation demos on breast cancer`
- `4. Explanation quality metrics`
- `4.5 Faithfulness comparison`
- `4.6 Stability comparison`
- `5. Causal ground-truth sandbox (Synthetic SCM)`
- `5.1 Ground-truth recovery metrics`
- `6. Novel idea module A: Conformal Explanation Sets (CES)`
- `6.1 Test CES coverage`
- `7. Novel idea module B: Attribution Drift Detector (ADD)`
- `7.1 Drift vs accuracy`
- `8. Neural explanations + sanity checks (Digits)`
- `8.1 Integrated Gradients visualization`
- `8.2 Sanity check: parameter randomization`
- `9. Strategic explainability stress test`
- `9.1 Background dependence`
- `10. Benchmark suite runner`
- `10.1 Export LaTeX tables`
- `11. Paper blueprint`

### `xai_epistemic_foundations_assignment.ipynb`
Sections:
- `Epistemic Foundations of Explainability in AI Systems - Full Assignment (Jupyter Notebook)`
- `Executive learning goals`
- `What you must submit (checklist)`
- `Primary conceptual basis for this assignment`
- `0. Environment setup`
- `If `shap` or `lime` are missing`
- `1. Epistemic framing: What counts as an explanation?`
- `1.1 Explanation target and purpose`
- `1.2 Causal vs correlational explanation`
- `2. Core predictive task (tabular) and evaluation baseline`
- `3. SHAP as a *distribution-dependent* local behavioral summary`
- `3.2 Background sensitivity (stability across baselines)`
- `3.3 Feature dependence: create correlated features and observe attribution ambiguity`
- `3.4 SHAP as explanation vs justification`
- `3.5 Alternative stability evaluation (no SHAP required)`
- `4. LIME: local surrogate explanations and the OOD neighborhood problem`
- `4.2 Parameter sensitivity: kernel width / discretization / number of samples`
- `4.3 OOD neighborhood diagnostics (why LIME can explain the wrong region)`
- `4.4 Alternative surrogate explanation (no LIME required)`
- `5. Local -> Global: why "many local explanations" can mislead`
- `6. Causal vs correlational explanation (synthetic SCM)`
- `7. Adversarial / strategic explainability: scaffolding "benign" explanations`
- `8. Attention is not automatically an explanation (toy transformer experiment)`
- `8.2 Compute token influence: gradients vs attention proxies`
- `8.3 Intervention test: ablate the trigger token and observe prediction change`
- `8.4 If you could not run the transformer experiment (no PyTorch)`
- `9. Mini mechanistic interpretability lab (interventions inside the network)`
- `10. Trust theater and calibrated reliance (simulation study)`
- `11. Final synthesis: An epistemically responsible XAI plan (capstone)`
- `References (from the provided report)`

### `xai_epistemic_foundations_ultra_advanced_notebook_v2.ipynb`
Sections:
- `Epistemic Foundations of Explainability (XAI) - Advanced Research Notebook`
- `Notebook roadmap`
- `How to use`
- `0.1 Experiment harness`
- `1. Datasets`
- `1.1 Quick sanity checks and baselines`
- `2. Explanation methods (implemented locally)`
- `2.4 Utilities`
- `3. Local explanation demos on breast cancer`
- `4. Explanation quality metrics`
- `4.5 Faithfulness comparison`
- `4.6 Stability comparison`
- `5. Causal ground-truth sandbox (Synthetic SCM)`
- `5.1 Ground-truth recovery metrics`
- `6. Novel idea module A: Conformal Explanation Sets (CES)`
- `6.1 Test CES coverage`
- `7. Novel idea module B: Attribution Drift Detector (ADD)`
- `7.1 Drift vs accuracy`
- `8. Neural explanations + sanity checks (Digits)`
- `8.1 Integrated Gradients visualization`
- `8.2 Sanity check: parameter randomization`
- `9. Strategic explainability stress test`
- `9.1 Background dependence`
- `10. Benchmark suite runner`
- `10.1 Export LaTeX tables`
- `11. Paper blueprint`
- `12. Advanced evaluation: ROAR (Remove and Retrain)`
- `12.1 Plot ROAR results`
- `13. Advanced topic: Counterfactual explanations & recourse`
- `13.1 Black-box counterfactual for XGBoost (random search)`
- `14. Multi-class explanations (Digits 0-9)`
- `14.1 Explain one example for a chosen class`
- `15. Occlusion sensitivity vs Integrated Gradients (CNN)`
- `16. ADD power study: p-value vs shift strength`
- `16.1 Plot power sweep`
- `17. Submission checklist`
- `18. Uncertainty quantification for attributions (bootstrap CIs)`
- `19. Ablations: background size sensitivity (distribution dependence)`
- `19.1 Plot background size ablation`
- `20. Ablations: LIME neighborhood sensitivity (kernel width / sample count)`
- `20.1 Visualize LIME sweep (stability vs faithfulness)`
- `21. Export figures for your LaTeX report`
- `22. Final "novel contribution" packaging advice`
- `If you choose CES:`
- `If you choose ADD:`
