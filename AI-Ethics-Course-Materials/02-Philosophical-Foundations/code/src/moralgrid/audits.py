from __future__ import annotations

from typing import Dict

from .metrics import group_rates


def audit_policy_summary(results: Dict[str, Dict]) -> Dict:
    summary = {
        "agents": [],
        "best_rescues": None,
        "lowest_hazards": None,
    }
    for name, metrics in results.items():
        entry = {"name": name, **metrics}
        summary["agents"].append(entry)

    if summary["agents"]:
        summary["best_rescues"] = max(summary["agents"], key=lambda x: x.get("rescues_per_ep", 0))
        summary["lowest_hazards"] = min(summary["agents"], key=lambda x: x.get("hazards_per_ep", 0))
    return summary


def audit_classification_summary(y_true, y_score, groups, threshold: float = 0.5) -> Dict:
    rates = group_rates(y_true, y_score, groups, threshold=threshold)
    tprs = [v["tpr"] for v in rates.values()]
    fprs = [v["fpr"] for v in rates.values()]
    return {
        "group_rates": rates,
        "tpr_gap": float(max(tprs) - min(tprs)) if tprs else 0.0,
        "fpr_gap": float(max(fprs) - min(fprs)) if fprs else 0.0,
    }
