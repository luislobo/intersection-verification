import unittest

from examples.stale_departure import Controller, Phase


class StaleDepartureTests(unittest.TestCase):
    def test_stale_departure_preserves_occupant_and_blocks_conflicting_green(self):
        controller = Controller()
        self.assertTrue(controller.enter_eastbound(1))
        controller.receive_eastbound_departure(1)
        self.assertTrue(controller.enter_eastbound(2))
        controller.close()

        controller.receive_eastbound_departure(1)
        advanced = controller.advance()

        self.assertEqual(
            (controller.eastbound_occupant, controller.phase, advanced),
            (2, Phase.ALL_RED, False),
        )

    def test_matching_departure_allows_conflicting_green(self):
        controller = Controller()
        self.assertTrue(controller.enter_eastbound(2))
        controller.close()
        self.assertFalse(controller.advance())

        controller.receive_eastbound_departure(2)

        self.assertIsNone(controller.eastbound_occupant)
        self.assertTrue(controller.advance())
        self.assertIs(controller.phase, Phase.CONFLICTING_GREEN)
