import numpy as np
import pandas as pd


def simulate_global_growth(
    panel,
    n_draws=2000,
    seed=42,
    base_growth=0.015,
    adoption_elasticity=0.03,
    shock_sd=0.02,
    supply_shock_sd=0.01,
    policy_buffer=0.0,
):
    """Monte Carlo global GDP growth draws (synthetic)."""
    latest = panel.sort_values("year").groupby("country").tail(1).reset_index(drop=True)
    weights = latest["gdp_usd"].astype(float).values
    adoption = latest["ai_adoption_index"].astype(float).values

    base = base_growth + policy_buffer + adoption_elasticity * adoption

    rng = np.random.default_rng(seed)
    shocks = rng.normal(0, shock_sd, size=(n_draws, len(adoption)))
    supply = rng.normal(0, supply_shock_sd, size=(n_draws, 1))

    growth = base + shocks + supply
    global_growth = np.average(growth, weights=weights, axis=1)
    return global_growth


def summarize_growth(draws):
    draws = np.asarray(draws, dtype=float)
    return pd.DataFrame({
        "stat": ["mean", "std", "p5", "p50", "p95"],
        "value": [
            draws.mean(),
            draws.std(),
            np.percentile(draws, 5),
            np.percentile(draws, 50),
            np.percentile(draws, 95),
        ],
    })


def sensitivity_tornado(panel, base_params, deltas, n_draws=1200, seed=42):
    """Generate tornado inputs showing mean growth impact from parameter shifts."""
    base_draws = simulate_global_growth(panel, n_draws=n_draws, seed=seed, **base_params)
    base_mean = float(np.mean(base_draws))

    rows = []
    for name, delta in deltas.items():
        low_params = base_params.copy()
        high_params = base_params.copy()
        low_params[name] = base_params[name] - delta
        high_params[name] = base_params[name] + delta

        low_mean = float(np.mean(simulate_global_growth(panel, n_draws=n_draws, seed=seed, **low_params)))
        high_mean = float(np.mean(simulate_global_growth(panel, n_draws=n_draws, seed=seed, **high_params)))

        rows.append({
            "parameter": name,
            "low_effect": low_mean - base_mean,
            "high_effect": high_mean - base_mean,
            "base_mean": base_mean,
        })

    return pd.DataFrame(rows).sort_values("high_effect")
