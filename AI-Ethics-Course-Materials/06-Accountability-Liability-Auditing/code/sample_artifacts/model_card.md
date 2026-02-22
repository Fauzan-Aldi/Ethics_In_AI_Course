# Model Card — FairHire v1.0.0

**System ID:** FairHire  
**Model version:** v1.0.0  
**Run ID:** 714f9c01  
**Generated at (UTC):** 2026-02-20T16:16:24.022496Z

## Model details
- Model type: Logistic Regression + StandardScaler
- Features: years_exp, test_score, edu_level, gap_months
- Protected attribute: group (excluded from training; used for auditing)

## Intended use
Provide a screening recommendation for recruiters; human makes final decision.

## Out-of-scope uses
Fully automated adverse actions; termination/promotion.

## Performance (overall)
- Accuracy: 0.822
- AUC: 0.564

## Subgroup performance and fairness audit summary
- Group A: selection_rate=1.000, TPR=1.000, FPR=1.000, n=1389
- Group B: selection_rate=1.000, TPR=1.000, FPR=1.000, n=611
- Disparate impact (B/A): 1.000
- Equal opportunity diff (TPR_B - TPR_A): -0.000

## Monitoring plan
Weekly drift monitoring; monthly fairness audit; incident triggers logged and escalated.
