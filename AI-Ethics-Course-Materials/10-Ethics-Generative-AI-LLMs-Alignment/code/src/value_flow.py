import numpy as np
import pandas as pd


def build_value_flow(readiness_df, seed=42):
    rng = np.random.default_rng(seed)
    df = readiness_df.copy()

    df["cluster"] = pd.qcut(
        df["readiness_index"],
        q=3,
        labels=["Frontier", "Emerging", "Core"],
    ).astype(str)

    base = np.log1p(df["gdp_pc_usd"])
    created = 55 * (0.6 * df["ai_adoption_index"] + 0.4 * df["readiness_index"])
    created = created * (1 + rng.normal(0, 0.08, len(df)))
    created = np.clip(created, 1, None)

    capture_rate = []
    for cluster in df["cluster"]:
        if cluster == "Core":
            rate = rng.uniform(0.62, 0.80)
        elif cluster == "Emerging":
            rate = rng.uniform(0.42, 0.60)
        else:
            rate = rng.uniform(0.25, 0.45)
        capture_rate.append(rate)

    df["value_created"] = created * (1 + 0.10 * _normalize(base))
    df["capture_rate"] = np.clip(capture_rate, 0.2, 0.85)
    df["value_captured"] = df["value_created"] * df["capture_rate"]
    df["net_outflow"] = df["value_created"] - df["value_captured"]

    summary = (
        df.groupby("cluster")[["value_created", "value_captured", "net_outflow", "capture_rate"]]
        .mean()
        .reset_index()
    )

    return df, summary


def _normalize(values):
    arr = np.asarray(values, dtype=float)
    vmin = np.nanmin(arr)
    vmax = np.nanmax(arr)
    if np.isclose(vmin, vmax):
        return np.zeros_like(arr)
    return (arr - vmin) / (vmax - vmin)
