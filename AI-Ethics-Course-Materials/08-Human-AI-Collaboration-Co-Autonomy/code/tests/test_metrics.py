import unittest

from human_ai_toolkit.metrics import (
    binary_classification_metrics,
    brier_score,
    calibration_hoeffding_bound,
    click_through_rate,
    expected_calibration_error,
)


class MetricsTest(unittest.TestCase):
    def test_ctr(self) -> None:
        self.assertAlmostEqual(click_through_rate(25, 100), 0.25)

    def test_binary_metrics(self) -> None:
        y_true = [1, 1, 0, 0]
        y_pred = [1, 0, 1, 0]
        m = binary_classification_metrics(y_true, y_pred)
        self.assertAlmostEqual(m["accuracy"], 0.5)
        self.assertAlmostEqual(m["precision"], 0.5)
        self.assertAlmostEqual(m["recall"], 0.5)
        self.assertAlmostEqual(m["fpr"], 0.5)
        self.assertAlmostEqual(m["fnr"], 0.5)

    def test_calibration_measures(self) -> None:
        y_true = [1, 1, 0, 0]
        probs = [0.9, 0.8, 0.4, 0.1]
        self.assertGreaterEqual(expected_calibration_error(y_true, probs, n_bins=4), 0.0)
        self.assertLessEqual(brier_score(y_true, probs), 1.0)

    def test_calibration_bound(self) -> None:
        bound_small = calibration_hoeffding_bound(100)
        bound_large = calibration_hoeffding_bound(1000)
        self.assertGreater(bound_small, bound_large)


if __name__ == "__main__":
    unittest.main()
