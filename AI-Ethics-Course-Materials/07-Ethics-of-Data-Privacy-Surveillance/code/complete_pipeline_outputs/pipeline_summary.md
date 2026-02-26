# Complete Pipeline Summary

## Scope
End-to-end accountability pipeline covering data, model, fairness, robustness, monitoring, and governance outputs.

## Dataset overview
```json
{
  "n_rows": 10000,
  "split": {
    "train": 6999,
    "val": 1500,
    "test": 1501
  },
  "target_positive_rate": 0.9108,
  "protected_groups": [
    "gender",
    "age_band",
    "eth_group"
  ]
}
```

## Threshold policy
- Baseline threshold: 0.500
- Mitigated threshold: 0.250

## Baseline metrics
```json
{
  "auroc": 0.7241753922414264,
  "average_precision": 0.9596979567697475,
  "brier": 0.07508688391122104,
  "ece": 0.01607803360199473,
  "precision": 0.9106666666666666,
  "recall": 0.9992684711046086,
  "f1": 0.9529124520404604,
  "tp": 1366,
  "fp": 134,
  "tn": 0,
  "fn": 1
}
```

## Mitigated metrics
```json
{
  "auroc": 0.7241753922414264,
  "average_precision": 0.9596979567697475,
  "brier": 0.07508688391122104,
  "ece": 0.01607803360199473,
  "precision": 0.9107261825449701,
  "recall": 1.0,
  "f1": 0.9532775453277545,
  "tp": 1367,
  "fp": 134,
  "tn": 0,
  "fn": 0
}
```

## Baseline fairness gaps
```json
{
  "age_band_selection_gap": 0.0033003300330033403,
  "age_band_tpr_gap": 0.003636363636365547,
  "age_band_fpr_gap": 1.2434497875801753e-13,
  "eth_group_selection_gap": 0.0028985507246376274,
  "eth_group_tpr_gap": 0.003267973856210249,
  "eth_group_fpr_gap": 6.006306563222097e-14,
  "gender_selection_gap": 0.0013245033112583293,
  "gender_tpr_gap": 0.0014641288433381305,
  "gender_fpr_gap": 1.8629542353210127e-13
}
```

## Mitigated fairness gaps
```json
{
  "age_band_selection_gap": 0.0,
  "age_band_tpr_gap": 1.3100631690576847e-14,
  "age_band_fpr_gap": 1.2434497875801753e-13,
  "eth_group_selection_gap": 0.0,
  "eth_group_tpr_gap": 4.773959005888173e-15,
  "eth_group_fpr_gap": 6.006306563222097e-14,
  "gender_selection_gap": 0.0,
  "gender_tpr_gap": 2.298161660974074e-14,
  "gender_fpr_gap": 1.8629542353210127e-13
}
```

## Completeness checks
- Reproducible seed used.
- Core subgroup metrics exported.
- Robustness suite exported.
- Monitoring drift snapshot exported.
- Governance risk summary exported.

Generated with seed=42.