import unittest
from ballistics_calculator_game import BallisticsCalculator

class TestBallisticsCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = BallisticsCalculator()

    def test_reachable_target(self):
        # Typical reachable target
        low, high = self.calculator.calculate_angles(50, 30, 0)
        self.assertIsNotNone(low)
        self.assertIsNotNone(high)
        self.assertLess(low, high)

    def test_unreachable_target(self):
        # Impossible target (too far for velocity)
        low, high = self.calculator.calculate_angles(10, 1000, 0)
        self.assertIsNone(low)
        self.assertIsNone(high)

    def test_negative_dx(self):
        # Target behind archer
        low, high = self.calculator.calculate_angles(50, -10, 0)
        self.assertIsNone(low)
        self.assertIsNone(high)

    def test_vertical_target(self):
        # Target directly above archer
        low, high = self.calculator.calculate_angles(50, 0, 10)
        self.assertIsNone(low)
        self.assertIsNone(high)

if __name__ == "__main__":
    unittest.main()
