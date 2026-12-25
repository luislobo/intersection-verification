import unittest

from scripts.departure_checks import check_violation, generated_cases, observations


class SpecificationTests(unittest.TestCase):
    def test_incomplete_or_wrong_counterexamples_fail(self):
        for output in ("ERROR: bad input", "UNCHECKED: timeout",
                       "COUNTEREXAMPLE: invariant Wrong is violated, by this trace:",
                       "COUNTEREXAMPLE: invariant NoConflictingGreenWithOccupant is violated, by this trace:\n"
                       "  8. Advance (line 46): phase = \"ConflictingGreen\", physical = 0, recorded = 0"):
            with self.subTest(output=output), self.assertRaises(ValueError):
                check_violation(output)

    def test_seed_replays_stale_and_matching_deliveries(self):
        cases = generated_cases(42)
        self.assertEqual(cases, generated_cases(42))
        self.assertNotEqual(cases, generated_cases(43))
        self.assertEqual(len(cases), 1000)
        self.assertTrue(any(a == b for a, b in cases))
        self.assertTrue(any(a != b for a, b in cases))
        self.assertEqual(observations("python", cases), [0 if a == b else a for a, b in cases])

    def test_unknown_adapter_and_out_of_domain_inputs_fail(self):
        for mode, pairs in (("unknown", [(1, 2)]), ("python", [(-1, 2)]),
                            ("lean", [(2, 0)]), ("lean", [(1, "2")])):
            with self.subTest(mode=mode, pairs=pairs), self.assertRaises(ValueError):
                observations(mode, pairs)
