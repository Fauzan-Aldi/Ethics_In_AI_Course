import unittest

from human_ai_toolkit.thresholds import (
    choose_threshold_by_objective,
    cost_sensitive_threshold,
    neyman_pearson_threshold,
)


class ThresholdsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.scores = [0.95, 0.90, 0.83, 0.61, 0.59, 0.52, 0.41, 0.33, 0.22, 0.10]
        self.labels = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]

    def test_neyman_pearson_constraint(self) -> None:
        res = neyman_pearson_threshold(self.scores, self.labels, alpha=0.2)
        self.assertLessEqual(res.fpr, 0.2 + 1e-9)

    def test_cost_sensitive_formula(self) -> None:
        th = cost_sensitive_threshold(cost_fp=2.0, cost_fn=8.0)
        self.assertAlmostEqual(th, 0.2)

    def test_objective_selection(self) -> None:
        res = choose_threshold_by_objective(self.scores, self.labels, objective="f1")
        self.assertGreaterEqual(res.f1, 0.0)
        self.assertLessEqual(res.f1, 1.0)


if __name__ == "__main__":
    unittest.main()
