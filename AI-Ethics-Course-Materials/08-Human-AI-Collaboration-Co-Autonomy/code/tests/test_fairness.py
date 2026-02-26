import unittest

from human_ai_toolkit.fairness import (
    bootstrap_gap_ci,
    equalized_odds_gaps,
    fairness_summary,
    subgroup_metrics,
)


class FairnessTest(unittest.TestCase):
    def setUp(self) -> None:
        self.labels = [1, 1, 0, 0, 1, 0, 1, 0]
        self.preds = [1, 1, 1, 0, 1, 0, 0, 0]
        self.probs = [0.91, 0.83, 0.71, 0.31, 0.77, 0.42, 0.59, 0.22]
        self.groups = ["a", "a", "a", "a", "b", "b", "b", "b"]

    def test_subgroup_metrics(self) -> None:
        rows = subgroup_metrics(self.labels, self.preds, self.groups)
        self.assertEqual(len(rows), 2)
        supports = sum(r.support for r in rows)
        self.assertEqual(supports, len(self.labels))

    def test_equalized_odds_gap(self) -> None:
        gaps = equalized_odds_gaps(self.labels, self.preds, self.groups)
        self.assertGreaterEqual(gaps["tpr_gap"], 0.0)
        self.assertGreaterEqual(gaps["fpr_gap"], 0.0)

    def test_summary_and_ci(self) -> None:
        summary = fairness_summary(self.labels, self.preds, self.probs, self.groups)
        self.assertIn("equalized_odds_max_gap", summary)

        ci = bootstrap_gap_ci(
            self.labels,
            self.preds,
            self.probs,
            self.groups,
            metric="equalized_odds_max_gap",
            n_bootstrap=80,
            seed=3,
        )
        self.assertLessEqual(ci["ci_lower"], ci["ci_upper"])


if __name__ == "__main__":
    unittest.main()
