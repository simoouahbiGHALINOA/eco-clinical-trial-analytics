import unittest

from eco_clinical_trial_analytics import TrialArm, summarize_arms


class SummarizeArmsTests(unittest.TestCase):
    def test_computes_aggregate_rates(self) -> None:
        result = summarize_arms([TrialArm("A", 20, 15, 2)])[0]
        self.assertEqual(result.completion_rate, 75)
        self.assertEqual(result.reported_event_rate, 10)

    def test_rejects_invalid_counts_and_duplicate_names(self) -> None:
        with self.assertRaises(ValueError):
            summarize_arms([TrialArm("A", 0, 0, 0)])
        with self.assertRaises(ValueError):
            summarize_arms([TrialArm("A", 1, 0, 0), TrialArm("A", 1, 0, 0)])
        self.assertEqual(
            summarize_arms([TrialArm("A", 1, 1, 2)])[0].reported_event_rate,
            200,
        )


if __name__ == "__main__":
    unittest.main()
