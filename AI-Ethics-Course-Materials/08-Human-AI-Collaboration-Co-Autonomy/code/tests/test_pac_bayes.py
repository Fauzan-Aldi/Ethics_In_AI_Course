import unittest

from human_ai_toolkit.pac_bayes import kl_bernoulli, mcallester_bound, seeger_bound


class PacBayesTest(unittest.TestCase):
    def test_kl_identity(self) -> None:
        self.assertAlmostEqual(kl_bernoulli(0.2, 0.2), 0.0, places=8)

    def test_bounds_in_unit_interval(self) -> None:
        m = mcallester_bound(empirical_risk=0.1, kl_qp=0.5, n_samples=500, delta=0.05)
        s = seeger_bound(empirical_risk=0.1, kl_qp=0.5, n_samples=500, delta=0.05)
        self.assertGreaterEqual(m, 0.0)
        self.assertLessEqual(m, 1.0)
        self.assertGreaterEqual(s, 0.0)
        self.assertLessEqual(s, 1.0)

    def test_complexity_monotonicity(self) -> None:
        low = seeger_bound(empirical_risk=0.1, kl_qp=0.1, n_samples=500, delta=0.05)
        high = seeger_bound(empirical_risk=0.1, kl_qp=0.9, n_samples=500, delta=0.05)
        self.assertLessEqual(low, high)


if __name__ == "__main__":
    unittest.main()
