# Topic 5: Trustworthiness, Explainability, Interpretability

## Contents

- **Epistemic Foundations of Explainability in AI Systems(ex).pdf** — Reading on epistemic foundations, SHAP/LIME/attention vs mechanistic interpretability, and recommendations.
- **Epistemic_Explainability_Demo.ipynb** — Implementation of the paper: method comparison table, explanation pipeline flowchart, fidelity–stability chart, SHAP and LIME demos with epistemic caveats, and validation steps (local fidelity, stability over seeds).

## Running the notebook

1. Create a virtual environment (recommended) and install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Start Jupyter and open `Epistemic_Explainability_Demo.ipynb`:

   ```bash
   jupyter notebook Epistemic_Explainability_Demo.ipynb
   ```

3. Run all cells (Kernel → Run All). The notebook uses `shap`, `lime`, `scikit-learn`, `matplotlib`, and `pandas`.

## Summary of what the notebook implements

| Section | Content |
|--------|--------|
| **Table 1** | Comparison of SHAP, TreeSHAP, LIME, attention, mechanistic interpretability (scope, model access, cost, fidelity, stability, use cases). |
| **Flowchart** | Explanation pipeline: input → model → output; explainer → explanation artifact → user decision; hidden issues and stakeholder factors. |
| **Fidelity vs stability** | Conceptual 2D chart placing each method. |
| **SHAP demo** | KernelExplainer on a small RF; caveats on background set and correlational (non-causal) semantics. |
| **LIME demo** | Same model; LIME explanations for one instance under two seeds to show instability. |
| **Validation** | SHAP additivity check; LIME weight variance across seeds. |
| **Summary** | Epistemic criteria and paper recommendations (fidelity, stability, scope, causal vs correlational). |
