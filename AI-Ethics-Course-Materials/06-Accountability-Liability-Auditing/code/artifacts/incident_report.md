# Incident Report — FairHire v1.0.0

**Run ID:** 40eeba81  
**Detected at (UTC):** 2026-02-20T22:13:27.976990Z  
**Trigger(s):** max_feature_psi=6.840 (>0.25) OR DI=1.000 (<0.8)

## Summary
Monitoring detected a potential serious incident indicating distribution shift and/or discriminatory outcomes risk.

## Impact assessment
- Affected batch: batch2
- Observed drift (max PSI): 6.840
- Disparate impact (B/A): 1.000

## Root cause analysis (RCA) — preliminary
- Hypothesis: applicant pool shift and proxy-feature effects increased group disparity.
- Evidence: monitoring_metrics.csv and drift breakdown in notebook.

## Immediate containment actions
- Escalate to compliance and HR leadership.
- Enable stricter human review for borderline cases.
- Temporarily adjust threshold or pause automated recommendations if required.

## Corrective / preventive actions
- Re-run subgroup evaluation on recent labeled outcomes.
- Consider bias mitigation, recalibration, or retraining with governance approval.
- Update AIA and model card if changes are deployed.

## Notifications
- Internal: AI Project Lead, Compliance Officer, CISO, Board Risk Owner.
- External: Regulators and affected parties per jurisdictional requirements (if threshold qualifies as reportable).
