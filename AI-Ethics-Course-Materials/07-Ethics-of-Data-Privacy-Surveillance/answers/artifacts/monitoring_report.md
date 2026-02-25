# Monitoring and Drift Report

## Monitoring Window

Simulated post-deployment batch.

## Thresholds

- KS: 0.1
- PSI: 0.2
- Categorical PSI-like: 0.2

## Drift Results

- `numeric/years_exp`: KS `0.0185`, PSI `0.0062`
- `numeric/test_score`: KS `0.2002`, PSI `0.2438` (ALERT)
- `numeric/portfolio_score`: KS `0.0277`, PSI `0.0068`
- `numeric/gap_months`: KS `0.2239`, PSI `0.3974` (ALERT)
- `categorical/gender`: PSI-like `0.0029`
- `categorical/age_band`: PSI-like `0.0015`
- `categorical/eth_proxy`: PSI-like `0.0024`
- `categorical/education`: PSI-like `0.0052`
- `categorical/job_family`: PSI-like `0.0467`

## Alerts

- `numeric/test_score` exceeded configured thresholds.
- `numeric/gap_months` exceeded configured thresholds.

## Response Playbook

1. Open incident ticket and attach monitoring snapshot.
2. Run subgroup fairness checks within 24 hours.
3. If multiple critical drifts persist, switch to human-confirm mode.
4. Retrain candidate model on refreshed data and compare fairness/performance before release.
5. Update AIA, audit plan, and incident log with final corrective actions.
