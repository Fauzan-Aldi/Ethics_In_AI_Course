"""Repository-wide contracts for canonical notebook and artifacts."""

from __future__ import annotations

from pathlib import Path


def repo_root() -> Path:
    # contracts.py -> human_ai_toolkit -> src -> code -> repo root
    return Path(__file__).resolve().parents[3]


CANONICAL_NOTEBOOK = Path("code/notebooks/human_ai/human_ai_interaction_paperready_v4.ipynb")
CANONICAL_EXECUTED_NOTEBOOK = Path(
    "code/artifacts/human_ai/canonical/run/human_ai_interaction_paperready_v4.executed.ipynb"
)
CANONICAL_ARTIFACT_DIR = Path("code/artifacts/human_ai/canonical")

REQUIRED_CANONICAL_ARTIFACTS = [
    "main_results.csv",
    "main_results.tex",
    "gaming_results.csv",
    "gaming_results.tex",
    "harm_vs_ctr.png",
    "harm_vs_wellbeingauc.png",
    "gamed_harm_vs_ctr.png",
    "gamed_harm_vs_wellbeingauc.png",
]

REQUIRED_NOTEBOOK_ANCHORS = [
    "setup--reproducibility",
    "environment-longitudinal-human-model",
    "metrics-engagement-harm-well-being-autonomy-fairness",
    "policies-baselines--proposed-a2sb",
    "causal-off-policy-evaluation-ipsdr",
]

ANALYSIS_ARTIFACT_DIR = Path("code/artifacts/human_ai/canonical/analysis")
REQUIRED_ANALYSIS_ARTIFACTS = [
    "domain_case_studies_summary.csv",
    "metric_worked_examples.csv",
    "threshold_selection_examples.csv",
    "pac_bayes_examples.csv",
    "fairness_worked_examples.csv",
    "fairness_group_metrics.csv",
    "ope_worked_examples.csv",
    "governance_gate_examples.csv",
    "compliance_workflow_examples.csv",
    "domain_governance_checklist.md",
]
