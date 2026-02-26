#!/usr/bin/env python3
"""Export governance templates such as RACI and procurement checklist."""

from __future__ import annotations

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import governance

OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    raci = governance.build_raci(
        tasks=[
            "Data collection",
            "Model training",
            "Fairness audit",
            "Deployment review",
        ],
        responsible=["Data Eng", "ML Eng", "AI Ethics", "ML Ops"],
        accountable=["Product", "Product", "Compliance", "Product"],
        consulted=["Legal", "Legal", "Legal", "Security"],
        informed=["Leadership", "Leadership", "Leadership", "Leadership"],
    )
    raci.to_csv(
        os.path.join(OUT_DIR, "raci_matrix.csv"), index=False
    )

    checklist = governance.procurement_checklist()
    with open(
        os.path.join(OUT_DIR, "procurement_checklist.json"), "w"
    ) as f:
        json.dump(checklist, f, indent=2)

    impact = governance.impact_assessment_template()
    with open(
        os.path.join(OUT_DIR, "impact_assessment_template.json"), "w"
    ) as f:
        json.dump(impact, f, indent=2)

    threats = governance.threat_register_template()
    threats.to_csv(
        os.path.join(OUT_DIR, "governance_threat_register.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
