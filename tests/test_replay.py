import unittest

from examples.replay import MovementOnly, capture
from examples.stale_departure import Controller


class ReplayTests(unittest.TestCase):
    def test_valid_trace_observes_blocked_and_successful_advance(self):
        rows = capture(Controller())
        self.assertEqual(rows[6:7], [("Receive", 1, "AllRed", 2, 2)],
                         "Row 7 must retain vehicle 2 after the stale departure for 1")
        self.assertEqual(rows[7:8], [("Blocked", 0, "AllRed", 2, 2)])
        self.assertEqual(len(rows), 11)
        self.assertEqual(rows[-1], ("Advance", 0, "ConflictingGreen", 0, 0))

    def test_movement_only_fault_is_visible_before_advance(self):
        rows = capture(MovementOnly())
        self.assertEqual(rows[:6], capture(Controller())[:6])
        self.assertEqual(rows[6], ("Receive", 1, "AllRed", 0, 2))
        self.assertEqual(rows[7], ("Advance", 0, "ConflictingGreen", 0, 2))
