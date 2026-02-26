import numpy as np
import pandas as pd


def _min_max_scale(values):
    arr = np.asarray(values, dtype=float)
    vmin = np.nanmin(arr)
    vmax = np.nanmax(arr)
    if np.isclose(vmin, vmax):
        return np.zeros_like(arr)
    return (arr - vmin) / (vmax - vmin)


def simulate_readiness_inputs(panel, seed=42):
    """Simulate institutional readiness inputs from the latest panel snapshot."""
    rng = np.random.default_rng(seed)
    latest = panel.sort_values("year").groupby("country").tail(1).reset_index(drop=True)

    gdp_pc = np.log1p(latest["gdp_pc_usd"])
    gdp_norm = _min_max_scale(gdp_pc)
    adop_norm = _min_max_scale(latest["ai_adoption_index"])

    digital = np.clip(0.55 * gdp_norm + 0.35 * adop_norm + rng.normal(0, 0.08, len(latest)), 0, 1)
    human = np.clip(0.60 * gdp_norm + rng.normal(0, 0.07, len(latest)), 0, 1)
    innovation = np.clip(0.50 * gdp_norm + 0.30 * adop_norm + rng.normal(0, 0.07, len(latest)), 0, 1)
    reg_quality = np.clip(0.45 * gdp_norm + rng.normal(0, 0.09, len(latest)), 0, 1)
    compute_access = np.clip(0.40 * gdp_norm + 0.45 * adop_norm + rng.normal(0, 0.08, len(latest)), 0, 1)
    energy = np.clip(0.35 * gdp_norm + rng.normal(0, 0.10, len(latest)), 0, 1)
    safety = np.clip(0.50 * gdp_norm + rng.normal(0, 0.10, len(latest)), 0, 1)

    return pd.DataFrame({
        "country": latest["country"],
        "digital_infra": digital,
        "human_capital": human,
        "innovation_base": innovation,
        "reg_quality": reg_quality,
        "compute_access": compute_access,
        "energy_transition": energy,
        "safety_institutions": safety,
        "gdp_pc_usd": latest["gdp_pc_usd"],
        "ai_adoption_index": latest["ai_adoption_index"],
    })


def build_readiness_index(df, weights=None):
    """Compute a composite readiness index from input columns."""
    cols = [
        "digital_infra",
        "human_capital",
        "innovation_base",
        "reg_quality",
        "compute_access",
        "energy_transition",
        "safety_institutions",
    ]
    if weights is None:
        weights = {
            "digital_infra": 0.16,
            "human_capital": 0.17,
            "innovation_base": 0.15,
            "reg_quality": 0.13,
            "compute_access": 0.15,
            "energy_transition": 0.10,
            "safety_institutions": 0.14,
        }

    df = df.copy()
    scaled = {}
    for col in cols:
        scaled[col] = _min_max_scale(df[col])

    index = np.zeros(len(df))
    for col in cols:
        index += weights.get(col, 0) * scaled[col]

    df["readiness_index"] = np.clip(index, 0, 1)
    return df


def build_policy_capacity(df, weights=None):
    """Compute a policy capacity index emphasizing governance levers."""
    cols = [
        "reg_quality",
        "safety_institutions",
        "energy_transition",
        "digital_infra",
    ]
    if weights is None:
        weights = {
            "reg_quality": 0.35,
            "safety_institutions": 0.30,
            "energy_transition": 0.20,
            "digital_infra": 0.15,
        }

    df = df.copy()
    index = np.zeros(len(df))
    for col in cols:
        index += weights.get(col, 0) * _min_max_scale(df[col])
    df["policy_capacity"] = np.clip(index, 0, 1)
    return df


def assign_readiness_cluster(readiness_index):
    """Map readiness index to qualitative clusters."""
    if readiness_index >= 0.67:
        return "Core"
    if readiness_index >= 0.40:
        return "Emerging"
    return "Frontier"
