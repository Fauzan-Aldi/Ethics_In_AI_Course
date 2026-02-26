"""Governance and release-gate utilities for human-AI deployments."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class ReleaseGateThresholds:
    max_harm_rate: float = 0.12
    max_worst_group_harm: float = 0.15
    max_regret_rate_increase: float = 0.02
    max_review_utilization: float = 0.85
    max_group_ece_gap: float = 0.08


@dataclass
class GateDecision:
    name: str
    observed: float
    threshold: float
    passed: bool
    direction: str

    def as_dict(self) -> dict:
        return {
            "gate": self.name,
            "observed": self.observed,
            "threshold": self.threshold,
            "passed": self.passed,
            "direction": self.direction,
        }


def _require_unit_interval(name: str, value: float) -> None:
    if not 0 <= value <= 1:
        raise ValueError(f"{name} must be in [0, 1]")


def evaluate_release_gates(metrics: Dict[str, float], thresholds: ReleaseGateThresholds | None = None) -> Dict[str, object]:
    if thresholds is None:
        thresholds = ReleaseGateThresholds()

    required = [
        "harm_rate",
        "worst_group_harm",
        "regret_rate_increase",
        "review_utilization",
        "group_ece_gap",
    ]
    for key in required:
        if key not in metrics:
            raise KeyError(f"missing required metric: {key}")
        _require_unit_interval(key, float(metrics[key]))

    gates = [
        GateDecision("harm_rate", float(metrics["harm_rate"]), thresholds.max_harm_rate, float(metrics["harm_rate"]) <= thresholds.max_harm_rate, "leq"),
        GateDecision(
            "worst_group_harm",
            float(metrics["worst_group_harm"]),
            thresholds.max_worst_group_harm,
            float(metrics["worst_group_harm"]) <= thresholds.max_worst_group_harm,
            "leq",
        ),
        GateDecision(
            "regret_rate_increase",
            float(metrics["regret_rate_increase"]),
            thresholds.max_regret_rate_increase,
            float(metrics["regret_rate_increase"]) <= thresholds.max_regret_rate_increase,
            "leq",
        ),
        GateDecision(
            "review_utilization",
            float(metrics["review_utilization"]),
            thresholds.max_review_utilization,
            float(metrics["review_utilization"]) <= thresholds.max_review_utilization,
            "leq",
        ),
        GateDecision(
            "group_ece_gap",
            float(metrics["group_ece_gap"]),
            thresholds.max_group_ece_gap,
            float(metrics["group_ece_gap"]) <= thresholds.max_group_ece_gap,
            "leq",
        ),
    ]

    passed_all = all(g.passed for g in gates)
    return {
        "passed": passed_all,
        "failed_gates": [g.name for g in gates if not g.passed],
        "gates": [g.as_dict() for g in gates],
    }


def incident_severity(harm_rate: float, worst_group_harm: float, review_utilization: float) -> str:
    for name, value in {
        "harm_rate": harm_rate,
        "worst_group_harm": worst_group_harm,
        "review_utilization": review_utilization,
    }.items():
        _require_unit_interval(name, value)

    score = 0.5 * harm_rate + 0.3 * worst_group_harm + 0.2 * review_utilization
    if score >= 0.35:
        return "critical"
    if score >= 0.24:
        return "high"
    if score >= 0.14:
        return "medium"
    return "low"


def escalation_decision(
    risk_probability: float,
    uncertainty: float,
    vulnerable_cohort: bool,
    domain: str,
) -> str:
    _require_unit_interval("risk_probability", risk_probability)
    _require_unit_interval("uncertainty", uncertainty)

    high_risk_domains = {"healthcare", "autonomous_vehicles", "biometric_id", "elections"}
    domain = domain.strip().lower()

    hitl_threshold = 0.65 if domain in high_risk_domains else 0.75
    hotl_threshold = 0.40 if domain in high_risk_domains else 0.50

    if vulnerable_cohort and risk_probability >= hotl_threshold:
        return "hitl"
    if risk_probability >= hitl_threshold or uncertainty >= 0.70:
        return "hitl"
    if risk_probability >= hotl_threshold or uncertainty >= 0.45:
        return "hotl"
    return "allow"


def compliance_workflow_steps() -> list[dict]:
    return [
        {
            "step": 1,
            "name": "pre_deploy_validation",
            "owner": "ml_policy",
            "artifact": "evaluation_ledger",
        },
        {
            "step": 2,
            "name": "gate_review",
            "owner": "governance_board",
            "artifact": "gate_decision_log",
        },
        {
            "step": 3,
            "name": "staged_rollout",
            "owner": "platform_ops",
            "artifact": "rollout_risk_memo",
        },
        {
            "step": 4,
            "name": "runtime_monitoring",
            "owner": "safety_ops",
            "artifact": "monitoring_snapshot",
        },
        {
            "step": 5,
            "name": "incident_response",
            "owner": "incident_commander",
            "artifact": "incident_packet",
        },
        {
            "step": 6,
            "name": "post_release_audit",
            "owner": "internal_audit",
            "artifact": "audit_summary",
        },
    ]
