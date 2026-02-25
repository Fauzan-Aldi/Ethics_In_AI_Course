This directory should contain the figures produced by the companion Jupyter notebook for the XAI assignment.

Expected filenames (place the generated images here):

- roc_pr_curves.png        # ROC and Precision-Recall curves for baseline models
- shap_beeswarm.png        # SHAP beeswarm summary plot
- shap_waterfall.png       # SHAP waterfall for a representative instance
- shap_stability_hist.png  # Histogram of SHAP stability metrics
- subgroup_heatmap.png     # Heatmap comparing local explanations across subgroups
- causal_vs_observational.png  # Observational vs interventional SCM curves
- kernelshap_scaffold.png  # KernelSHAP attributions for the adversarial scaffold
- lime_bar_chart.png       # LIME surrogate coefficients bar chart
- lime_perturb_scatter.png # LIME perturbation neighborhood scatter plot
- lime_ood_hist.png        # LIME perturbations vs real-data OOD histogram
- ood_histogram.png        # OOD detector histogram
- token_importance.png     # Attention vs gradient importance visualization
- patch_effect.png         # Mechanistic patching effect on model output
- trust_theater_accuracy.png # Trust / accuracy bar chart from the simulation

How to generate:
1. Open the assignment notebook and run all cells end-to-end. The notebook saves figures into this `figs/` directory by default.
2. If figures are not present, run the specific plotting cells in the notebook that create the corresponding figure names.

If you want me to generate and insert concrete figures into the report, I can run the notebook (if you permit execution here) and save the outputs into this directory.
