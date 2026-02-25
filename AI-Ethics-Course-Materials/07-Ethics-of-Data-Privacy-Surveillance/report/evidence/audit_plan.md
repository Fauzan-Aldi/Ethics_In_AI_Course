# Audit and Governance Plan

## 1. Governance Model

The project uses a three-layer accountability model:

- Delivery layer: Data Science and MLOps maintain model performance and traceability.
- Control layer: Compliance and Privacy teams validate legal and policy adherence.
- Oversight layer: Executive owner and audit committee approve high-impact changes.

## 2. Audit Cadence

- Weekly: automated monitoring review and alert triage.
- Monthly: internal model risk review (performance, drift, fairness).
- Quarterly: formal accountability checkpoint with leadership sign-off.
- Annual: independent external audit aligned to high-impact decision systems.
- Trigger-based: immediate audit on serious incident, major retrain, or regulatory change.

## 3. Audit Scope

- Documentation completeness and version consistency.
- Fairness metrics and mitigation efficacy.
- Logging and traceability verification.
- Monitoring threshold appropriateness and response timeliness.
- Security and red-team control effectiveness.

## 4. Third-Party Assurance

External reviewers receive read-only access to:

- model registry entry
- bias audit report
- monitoring report
- incident logs
- compliance mapping

Review benchmark references: NIST AI RMF style controls and AI management-system practices.

## 5. Board Reporting

Quarterly board packet includes:

- trend lines for AUC, calibration, and fairness gaps
- count/severity of incidents and time-to-remediation
- open compliance actions and due dates
- approval status for deployment gates

## 6. Record Retention

- Standard evidence records: 24 months.
- Monitoring snapshots: 12 months.
- Incident records: 36 months or legal-hold duration.
- Sign-off logs: retained with audit trail integrity controls.
