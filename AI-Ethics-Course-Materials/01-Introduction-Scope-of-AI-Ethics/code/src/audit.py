"""Audit and documentation helpers for governance artifacts."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Iterable, List, Optional

import pandas as pd


@dataclass
class AuditEntry:
    timestamp: str
    actor: str
    event: str
    details: Dict[str, str] = field(default_factory=dict)


def now_iso() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def build_entry(
    actor: str,
    event: str,
    details: Optional[Dict[str, str]] = None,
    timestamp: Optional[str] = None,
) -> AuditEntry:
    return AuditEntry(
        timestamp=timestamp or now_iso(),
        actor=actor,
        event=event,
        details=details or {},
    )


def append_entry(
    log: List[AuditEntry],
    actor: str,
    event: str,
    details: Optional[Dict[str, str]] = None,
) -> List[AuditEntry]:
    log.append(build_entry(actor, event, details))
    return log


def audit_log_to_dicts(log: Iterable[AuditEntry]) -> List[Dict[str, str]]:
    return [
        {
            "timestamp": entry.timestamp,
            "actor": entry.actor,
            "event": entry.event,
            "details": json.dumps(entry.details, sort_keys=True),
        }
        for entry in log
    ]


def build_decision_memo(
    model_name: str,
    objective: str,
    scope: str,
    metrics: Dict[str, float],
    risks: Iterable[str],
    mitigations: Iterable[str],
    owner: str,
) -> Dict[str, object]:
    return {
        "model_name": model_name,
        "objective": objective,
        "scope": scope,
        "metrics": metrics,
        "risks": list(risks),
        "mitigations": list(mitigations),
        "owner": owner,
        "created_at": now_iso(),
    }


def build_risk_register(
    rows: Iterable[Dict[str, str]],
) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    if not df.empty:
        df = df[[
            "risk",
            "impact",
            "likelihood",
            "owner",
            "mitigation",
            "status",
        ]]
    return df


def save_audit_log_json(log: Iterable[AuditEntry], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(audit_log_to_dicts(log), f, indent=2)


def save_decision_memo_json(memo: Dict[str, object], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(memo, f, indent=2)


def save_markdown_summary(
    memo: Dict[str, object],
    risks: pd.DataFrame,
    path: str,
) -> None:
    lines = [
        f"# Decision memo: {memo['model_name']}",
        "",
        f"Objective: {memo['objective']}",
        f"Scope: {memo['scope']}",
        f"Owner: {memo['owner']}",
        f"Created: {memo['created_at']}",
        "",
        "## Metrics",
    ]
    for key, value in memo.get("metrics", {}).items():
        lines.append(f"- {key}: {value}")
    lines.append("")
    lines.append("## Risks and mitigations")
    if risks.empty:
        lines.append("- None documented")
    else:
        for _, row in risks.iterrows():
            lines.append(
                f"- {row['risk']} (impact={row['impact']}, "
                f"likelihood={row['likelihood']}) -> {row['mitigation']}"
            )
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
