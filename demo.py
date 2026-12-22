"""Generic local/CI sandbox. Run: python demo.py"""
import unittest
from decimal import Decimal, ROUND_HALF_UP

def total(prices):
    """Sum nonnegative decimal prices and round the final total to cents."""
    values = [Decimal(str(price)) for price in prices]
    if any(not value.is_finite() or value < 0 for value in values):
        raise ValueError("Prices must be finite and nonnegative")
    return sum(values, Decimal("0")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

class TotalTests(unittest.TestCase):
    def test_whole_numbers(self):
        self.assertEqual(total(["10", "20"]), Decimal("31.00"))

    def test_decimal_addition(self):
        self.assertEqual(total(["0.10", "0.20"]), Decimal("0.30"))

    def test_round_final_total(self):
        self.assertEqual(total(["1.005", "1.005"]), Decimal("2.01"))

    def test_empty(self):
        self.assertEqual(total([]), Decimal("0.00"))

    def test_reject_invalid_prices(self):
        for price in ["-1", "NaN", "Infinity"]:
            with self.subTest(price=price), self.assertRaises(ValueError):
                total([price])

if __name__ == "__main__":
    unittest.main(verbosity=2)
