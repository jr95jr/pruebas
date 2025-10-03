import unittest
from decimal import Decimal
from domain import convert

class TestConvert(unittest.TestCase):

    def test_amount_100_fx_6_96(self):
        self.assertEqual(convert(100, 6.96), Decimal("685.96"))

    def test_amount_10_5_fx_6_96(self):
        self.assertEqual(convert(10.5, 6.96), Decimal("71.76"))

    def test_amount_250_75_fx_6_9(self):
        self.assertEqual(convert(250.75, 6.9), Decimal("1705.65"))

    def test_below_minimum(self):
        with self.assertRaises(ValueError) as cm:
            convert(1.0, 1.05)
        self.assertIn('Below minimum payout', str(cm.exception))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            convert(0, 6.9)
        with self.assertRaises(ValueError):
            convert(10, 0)
        with self.assertRaises(ValueError):
            convert(-5, 6.9)

if __name__ == '__main__':
    unittest.main()
