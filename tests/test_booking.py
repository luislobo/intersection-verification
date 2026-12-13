import unittest

from examples.booking import Desk


class BookingTests(unittest.TestCase):
    def test_lost_reply_retry_returns_one_receipt(self):
        desk = Desk()
        desk.hold(1, "A")
        first = desk.confirm(1, "A")  # Simulate losing the reply before delivery.
        self.assertEqual(desk.confirm(1, "A"), first)
        self.assertEqual(desk.tickets, [(1, "A")])
        self.assertFalse(desk.expire(1))

    def test_expired_hold_cannot_claim_new_reservation(self):
        desk = Desk()
        desk.hold(1, "A")
        self.assertFalse(desk.hold(2, "B"))
        self.assertTrue(desk.expire(1))
        self.assertTrue(desk.hold(2, "B"))
        with self.assertRaises(ValueError):
            desk.confirm(1, "A")
        self.assertEqual(desk.active, 2)
        self.assertEqual(desk.confirm(2, "B"), (2, "B"))

    def test_delayed_messages_never_reopen_old_sale(self):
        desk = Desk()
        desk.hold(1, "A")
        receipt = desk.confirm(1, "A")
        self.assertTrue(desk.cancel(1))
        desk.hold(2, "B")
        self.assertFalse(desk.cancel(1))
        self.assertEqual(desk.confirm(1, "A"), receipt)
        self.assertEqual(desk.active, 2)
        self.assertEqual(len(desk.tickets), 1)

    def test_reuse_with_different_intent_is_rejected(self):
        desk = Desk()
        desk.hold(1, "A")
        desk.confirm(1, "A")
        with self.assertRaises(ValueError):
            desk.confirm(1, "B")
        self.assertEqual(desk.tickets, [(1, "A")])
