# Monitoring and Drift Report

## 1. Monitoring Window

- Window type: simulated post-deployment batch
- Date: 2026-02-24
- System ID: `HA-20260222-a26b56`

## 2. Alert Thresholds

- KS: `0.10`
- PSI (numeric): `0.20`
- PSI-like (categorical): `0.20`

## 3. Drift Results

### Numeric features

- `years_exp`: KS `0.0185`, PSI `0.0062`
- `test_score`: KS `0.2002`, PSI `0.2438` (ALERT)
- `portfolio_score`: KS `0.0277`, PSI `0.0068`
- `gap_months`: KS `0.2239`, PSI `0.3974` (ALERT)

### Categorical features

- `gender`: PSI-like `0.0029`
- `age_band`: PSI-like `0.0015`
- `eth_proxy`: PSI-like `0.0024`
- `education`: PSI-like `0.0052`
- `job_family`: PSI-like `0.0467`

## 4. Triggered Alerts

1. `test_score`: exceeded both KS and PSI thresholds.
2. `gap_months`: exceeded both KS and PSI thresholds.

## 5. Response Playbook

- Level 1 (single feature drift):
  - Open incident ticket.
  - Run subgroup fairness check in 24 hours.
  - Increase sampling for manual review.
- Level 2 (multiple critical drifts or fairness degradation):
  - Freeze model version for new decisions.
  - Route all decisions to human override mode.
  - Retrain candidate model on refreshed data.
- Level 3 (evidence of harm):
  - Escalate to compliance and legal immediately.
  - Execute incident protocol and regulator notification review.
  - Update AIA risk register and publish corrective action log.

## 6. Recommendation

Current monitoring state is amber. Continue in controlled mode only; do not expand deployment until drift sources are mitigated and post-retrain fairness checks pass.
