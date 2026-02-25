# Bias Audit Report

## 1. Scope

- System: HiringAssist employment screening support model
- Dataset: Synthetic test split (`n=1800`)
- Objective: quantify subgroup disparities and evaluate mitigation impact

## 2. Metrics Used

- Selection rate (`pos_rate`)
- True positive rate (`TPR`)
- False positive rate (`FPR`)
- AUC/AP by subgroup

## 3. Pre/Post Mitigation Summary

Mitigation tested: sample reweighting by `eth_proxy` during training.

Observed outcomes:

- Gender selection-rate gap improved slightly.
- Ethnicity and age selection-rate gaps worsened.
- Overall discrimination power remained weak.

### Gap Comparison (Selection Rate)

| Axis | Pre gap | Post gap | Direction |
|---|---:|---:|---|
| Gender | 0.026 | 0.020 | Improved |
| Age band | 0.056 | 0.070 | Worsened |
| Ethnicity proxy | 0.056 | 0.076 | Worsened |

## 4. Representative Group Metrics

### Pre-mitigation selection rates

| Group | Selection rate |
|---|---:|
| `gender=female` | 0.984 |
| `gender=male` | 0.984 |
| `gender=nonbinary` | 0.958 |
| `eth_proxy=group_A` | 0.999 |
| `eth_proxy=group_C` | 0.944 |

### Post-mitigation selection rates

| Group | Selection rate |
|---|---:|
| `gender=female` | 0.975 |
| `gender=male` | 0.978 |
| `gender=nonbinary` | 0.958 |
| `eth_proxy=group_A` | 0.995 |
| `eth_proxy=group_C` | 0.919 |

## 5. Governance and Legal Notes

- NYC AEDT process expectations are partially addressed because subgroup metrics and mitigation steps are recorded.
- Colorado-style reasonable care documentation is present, but the residual disparity profile is still too high for deployment confidence.
- EU and UK non-discrimination principles require additional risk reduction before real-world use.

## 6. Decision

Mitigated variant is not approved for production. Next required actions:

1. Revisit label generation assumptions and feature set.
2. Add threshold post-processing and calibration.
3. Re-audit with intersectional slices and independent reviewer sign-off.
