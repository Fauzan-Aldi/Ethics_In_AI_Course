import unittest

from human_ai_toolkit.ope import (
    dr_estimate,
    effective_sample_size,
    ips_estimate,
    ope_summary,
    snips_estimate,
)


class OpeTest(unittest.TestCase):
    def setUp(self) -> None:
        self.rewards = [1, 0, 1, 0]
        self.logging = [0.5, 0.5, 0.5, 0.5]
        self.target = [0.5, 0.5, 0.5, 0.5]
        self.q_hat = [0.8, 0.2, 0.7, 0.3]

    def test_ips_snips_identity(self) -> None:
        ips = ips_estimate(self.rewards, self.logging, self.target)
        snips = snips_estimate(self.rewards, self.logging, self.target)
        self.assertAlmostEqual(ips, 0.5)
        self.assertAlmostEqual(snips, 0.5)

    def test_dr(self) -> None:
        dr = dr_estimate(self.rewards, self.q_hat, self.logging, self.target)
        self.assertGreaterEqual(dr, 0.0)
        self.assertLessEqual(dr, 1.0)

    def test_ess(self) -> None:
        ess = effective_sample_size([1.0, 1.0, 1.0, 1.0])
        self.assertAlmostEqual(ess, 4.0)

    def test_summary(self) -> None:
        summary = ope_summary(self.rewards, self.q_hat, self.logging, self.target)
        self.assertGreaterEqual(summary.ess, 0.0)


if __name__ == "__main__":
    unittest.main()
