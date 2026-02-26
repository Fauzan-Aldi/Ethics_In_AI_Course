#!/usr/bin/env python3
"""Create audit artifacts for governance documentation."""

from __future__ import annotations

import os
import sys

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import audit


OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    log = []
    audit.append_entry(
        log,
        actor="data_science",
        event="model_trained",
        details={"dataset": "compas_synth", "version": "v1"},
    )
    audit.append_entry(
        log,
        actor="governance",
        event="risk_review",
        details={"review_id": "RR-001", "outcome": "approved"},
    )

    risk_rows = [
        {
            "risk": "Disparate impact",
            "impact": "High",
            "likelihood": "Medium",
            "owner": "Compliance",
            "mitigation": "Quarterly fairness audit",
            "status": "Open",
        },
        {
            "risk": "Calibration drift",
            "impact": "Medium",
            "likelihood": "Medium",
            "owner": "ML Ops",
            "mitigation": "Monthly calibration check",
            "status": "Open",
        },
    ]
    risk_register = audit.build_risk_register(risk_rows)
    memo = audit.build_decision_memo(
        model_name="log_reg_baseline",
        objective="Predict two-year recidivism risk",
        scope="Internal evaluation only",
        metrics={"accuracy": 0.71, "tpr": 0.78, "fpr": 0.17},
        risks=[row["risk"] for row in risk_rows],
        mitigations=[row["mitigation"] for row in risk_rows],
        owner="AI Ethics Lead",
    )

    audit.save_audit_log_json(log, os.path.join(OUT_DIR, "audit_log.json"))
    risk_register.to_csv(
        os.path.join(OUT_DIR, "risk_register.csv"), index=False
    )
    audit.save_decision_memo_json(
        memo, os.path.join(OUT_DIR, "decision_memo.json")
    )
    audit.save_markdown_summary(
        memo, risk_register, os.path.join(OUT_DIR, "decision_memo.md")
    )


if __name__ == "__main__":
    main()
