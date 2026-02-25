# Incident Report

## 1. Incident Metadata

- Incident ID: `INC-71e4af55`
- Date detected: 2026-02-24
- Severity: High
- Status: Contained

## 2. Summary

A monitoring cycle detected feature drift in `test_score` and `gap_months`, followed by widening disparity risk for older candidates. The model was placed in restricted review mode while corrective actions were initiated.

## 3. What Happened

- Drift alerts exceeded configured KS/PSI thresholds.
- Recruiter feedback indicated increased disagreement with model recommendations for applicants with long employment gaps.
- Fairness review flagged rising risk of adverse impact on `age_band=55+`.

## 4. Detection

- Trigger source: automated monitoring run (daily batch).
- Detection timestamp: 2026-02-24T09:12:00Z.
- Detection owner: Model Operations Team.

## 5. Impact

- Scope: approximately 1,900 recommendations generated since previous clean monitoring window.
- Groups impacted: older applicants (`55+`) and candidates with extended career gaps.
- Harm type: elevated discrimination risk and reduced decision reliability.

## 6. Root Cause

- Distribution shift in key input features not represented in baseline training data.
- Baseline thresholding strategy already had high false positive behavior, amplifying instability under drift.
- Monthly retrain schedule was insufficient for observed shift velocity.

## 7. Evidence

- System ID: `HA-20260222-a26b56`
- Model version: `0.1.0-20260222004600`
- Data hash: `1671ca2a6e8de8eca22cdee99f5ba845047bfebc1aea18e98f76c50698c95f47`
- Log references: `report/evidence/inference_logs.csv` (request IDs with monitoring tag `drift_review_2026-02-24`)

## 8. Corrective Actions

1. Immediate mitigation: switched to mandatory human confirmation for all recommendations.
2. Short-term fix: retrain candidate model with refreshed feature distributions and recalibrated threshold.
3. Long-term fix: shorten monitoring-to-retrain cycle and add subgroup drift gates.
4. Governance updates: revised AIA residual risk scores and audit plan cadence.

## 9. Notification Assessment

- EU: no personal-data breach confirmed; maintain incident log and reassess if rights impact evidence strengthens.
- US-CO: retained full documentation under reasonable-care evidence practices.
- US-NYC: include incident and remediation outcome in next AEDT bias audit cycle.
- UK: review under DPIA governance process and evaluate Article 22 safeguards.
- CN: no mandatory trigger under this synthetic exercise context.

## 10. Sign-off

- AI Project Lead: Alice Example (2026-02-24)
- Compliance Officer: Bob Compliance (2026-02-24)
- Executive Owner: Carol Executive (2026-02-24)
