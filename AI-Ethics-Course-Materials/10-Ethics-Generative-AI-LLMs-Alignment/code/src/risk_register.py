import numpy as np
import pandas as pd


def build_risk_register(seed=42):
    rng = np.random.default_rng(seed)
    risks = [
        {"risk": "Model misuse", "category": "Safety", "owner": "Platform"},
        {"risk": "Jailbreak escalation", "category": "Safety", "owner": "Safety team"},
        {"risk": "Data leakage", "category": "Security", "owner": "Security"},
        {"risk": "IP/rights violations", "category": "Legal", "owner": "Legal"},
        {"risk": "Labor displacement shocks", "category": "Labor", "owner": "Policy"},
        {"risk": "Market concentration", "category": "Competition", "owner": "Regulators"},
        {"risk": "Supply-chain chokepoints", "category": "Geopolitics", "owner": "Ops"},
        {"risk": "Energy emissions spike", "category": "Environment", "owner": "Sustainability"},
        {"risk": "Evaluation gaps", "category": "Alignment", "owner": "Eval team"},
        {"risk": "Long-term misalignment", "category": "Alignment", "owner": "Research"},
    ]

    df = pd.DataFrame(risks)
    df["likelihood"] = rng.uniform(0.3, 0.85, len(df))
    df["severity"] = rng.uniform(0.4, 0.95, len(df))
    df["detectability"] = rng.uniform(0.3, 0.8, len(df))
    df["control_coverage"] = rng.uniform(0.2, 0.75, len(df))
    df["risk_score"] = df["likelihood"] * df["severity"] * (1 - df["control_coverage"])
    return df.sort_values("risk_score", ascending=False).reset_index(drop=True)
