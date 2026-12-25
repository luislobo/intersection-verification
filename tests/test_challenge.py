"""Keep the same witnesses for the required offline lab and optional runner."""
from pathlib import Path
import unittest

from scripts.challenge import weaken, check_fault, check_exploration

MODEL = Path(__file__).resolve().parents[1] / "models/tla/StaleDeparture.tla"


class ChallengeTests(unittest.TestCase):
    def test_only_the_fact_under_test_changes(self):
        src = MODEL.read_text()
        weak = weaken(src)
        self.assertEqual(weak.replace("=> recorded = Empty", "=> physical = Empty"), src)
        for bad in (weak, src + src):
            with self.assertRaises(ValueError):
                weaken(bad)

    def test_incomplete_or_unchecked_search_is_inconclusive(self):
        for output in ("20 distinct states found, 0 states left on queue.",
                       "Model checking completed. No error has been found.\n"
                       "20 distinct states found, 1 states left on queue."):
            with self.assertRaises(ValueError):
                check_exploration(output, 20)

    def test_an_unrelated_violation_is_not_the_expected_trace(self):
        for bad in ("Invariant Other is violated.", "State 8: <Advance>\n/\\ physical = 2"):
            with self.assertRaises(ValueError):
                check_fault(bad)
