import numpy as np
import pandas as pd


def transparency_report(corpus: pd.DataFrame):
    return {
        "N_docs": int(len(corpus)),
        "pct_opted_out": float(corpus["opt_out"].mean()) if "opt_out" in corpus else None,
        "license_counts": corpus["license"].value_counts().to_dict() if "license" in corpus else {},
        "top_domains": corpus["domain"].value_counts().head(5).to_dict() if "domain" in corpus else {},
        "total_tokens": int(corpus["tokens"].sum()) if "tokens" in corpus else None,
    }


def filter_for_training(df: pd.DataFrame, region_policy: str):
    df = df.copy()
    log = []
    if region_policy.lower() == "eu_tdm_optout":
        kept = df[~df["opt_out"]].copy()
        dropped = df[df["opt_out"]].copy()
        log.append({
            "policy": "eu_tdm_optout",
            "kept": int(len(kept)),
            "dropped_optout": int(len(dropped)),
        })
        return kept, pd.DataFrame(log)

    if region_policy.lower() == "us_fair_use_toy":
        df["rights_holder_queryable"] = (df["license"] == "All-Rights-Reserved")
        log.append({
            "policy": "us_fair_use_toy",
            "kept": int(len(df)),
            "queryable_arr": int(df["rights_holder_queryable"].sum()),
        })
        return df, pd.DataFrame(log)

    raise ValueError("Unknown region_policy. Use 'eu_tdm_optout' or 'us_fair_use_toy'.")


def assign_tier(compute_value: float, tiers):
    for name, thresh, _ in tiers:
        if compute_value < thresh:
            return name
    return "Tier 4+"


def tier_crossings(a, b, tiers):
    crossings = []
    for name, thresh, action in tiers:
        month = (np.log(thresh) - b) / a
        crossings.append({
            "tier": name,
            "threshold": float(thresh),
            "est_month": float(month),
            "action": action,
        })
    return crossings
