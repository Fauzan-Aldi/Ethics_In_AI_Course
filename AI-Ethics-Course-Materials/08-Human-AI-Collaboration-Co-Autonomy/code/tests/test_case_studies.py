import unittest

from human_ai_toolkit.case_studies import default_case_studies, evaluate_all_case_studies


class CaseStudiesTest(unittest.TestCase):
    def test_domain_coverage(self) -> None:
        domains = {c.domain for c in default_case_studies()}
        required = {
            "healthcare",
            "education",
            "elections",
            "autonomy",
            "cybersecurity",
            "hiring_hr",
            "biometric_id",
            "autonomous_vehicles",
        }
        self.assertTrue(required.issubset(domains))

    def test_evaluation_rows(self) -> None:
        rows = evaluate_all_case_studies(alpha=0.1)
        self.assertGreaterEqual(len(rows), 8)
        for row in rows:
            self.assertIn("np_threshold", row)
            self.assertIn("np_fpr", row)


if __name__ == "__main__":
    unittest.main()
