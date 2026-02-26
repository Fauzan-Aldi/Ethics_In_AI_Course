"""Governance templates and planning utilities."""

from __future__ import annotations

from typing import Dict, Iterable, List

import pandas as pd


def build_raci(
    tasks: Iterable[str],
    responsible: Iterable[str],
    accountable: Iterable[str],
    consulted: Iterable[str],
    informed: Iterable[str],
) -> pd.DataFrame:
    rows: List[Dict[str, str]] = []
    for task, r, a, c, i in zip(
        tasks, responsible, accountable, consulted, informed
    ):
        rows.append(
            {
                "task": task,
                "responsible": r,
                "accountable": a,
                "consulted": c,
                "informed": i,
            }
        )
    return pd.DataFrame(rows)


def impact_assessment_template() -> Dict[str, object]:
    return {
        "purpose": "",
        "stakeholders": [],
        "data_sources": [],
        "deployment_context": "",
        "risks": [],
        "mitigations": [],
        "monitoring_plan": "",
        "owner": "",
    }


def procurement_checklist() -> List[str]:
    return [
        "Vendor provides model card and data documentation",
        "Security review completed and pen test summary shared",
        "Bias and fairness evaluation by subgroup",
        "Incident response plan and escalation path",
        "Data retention and deletion policy",
        "Audit log access and export format",
        "Service-level objectives documented",
    ]


def threat_register_template() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "threat": "Adversarial inputs",
                "impact": "High",
                "likelihood": "Medium",
                "mitigation": "Robustness testing, input validation",
            },
            {
                "threat": "Data leakage",
                "impact": "High",
                "likelihood": "Low",
                "mitigation": "Access controls, DP noise, audits",
            },
        ]
    )
