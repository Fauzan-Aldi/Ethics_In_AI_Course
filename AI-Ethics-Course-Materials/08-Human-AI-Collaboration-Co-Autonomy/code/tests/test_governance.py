import unittest

from human_ai_toolkit.governance import (
    ReleaseGateThresholds,
    compliance_workflow_steps,
    escalation_decision,
    evaluate_release_gates,
    incident_severity,
)


class GovernanceTest(unittest.TestCase):
    def test_release_gate_pass(self) -> None:
        thresholds = ReleaseGateThresholds()
        metrics = {
            "harm_rate": 0.1,
            "worst_group_harm": 0.12,
            "regret_rate_increase": 0.01,
            "review_utilization": 0.7,
            "group_ece_gap": 0.05,
        }
        result = evaluate_release_gates(metrics, thresholds)
        self.assertTrue(result["passed"])

    def test_release_gate_fail(self) -> None:
        thresholds = ReleaseGateThresholds()
        metrics = {
            "harm_rate": 0.2,
            "worst_group_harm": 0.12,
            "regret_rate_increase": 0.01,
            "review_utilization": 0.7,
            "group_ece_gap": 0.05,
        }
        result = evaluate_release_gates(metrics, thresholds)
        self.assertFalse(result["passed"])
        self.assertIn("harm_rate", result["failed_gates"])

    def test_severity_and_routing(self) -> None:
        severity = incident_severity(harm_rate=0.2, worst_group_harm=0.3, review_utilization=0.8)
        self.assertIn(severity, {"low", "medium", "high", "critical"})

        route = escalation_decision(0.7, 0.2, vulnerable_cohort=False, domain="healthcare")
        self.assertIn(route, {"allow", "hotl", "hitl"})

    def test_workflow_steps(self) -> None:
        steps = compliance_workflow_steps()
        self.assertGreaterEqual(len(steps), 5)


if __name__ == "__main__":
    unittest.main()
