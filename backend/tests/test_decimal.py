import unittest
from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP


class TestDecimal(unittest.TestCase):
    def test_quantize_to_two_decimal_places(self):
        cases = {
            "15.6789": "15.68",
            "8.1234": "8.12",
            "32.4000": "32.40",
        }

        for value, expected in cases.items():
            with self.subTest(value=value):
                result = Decimal(value).quantize(Decimal("0.01"))
                self.assertEqual(result, Decimal(expected))
                self.assertIsInstance(result, Decimal)

    def test_half_up_rounds_ties_up(self):
        self.assertEqual(
            Decimal("1.245").quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP,
            ),
            Decimal("1.25"),
        )

    def test_half_even_rounds_ties_to_even_digit(self):
        self.assertEqual(
            Decimal("1.245").quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_EVEN,
            ),
            Decimal("1.24"),
        )
        self.assertEqual(
            Decimal("1.255").quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_EVEN,
            ),
            Decimal("1.26"),
        )

    def test_rounding_each_item_before_sum_differs_from_final_rounding(self):
        costs = [Decimal("0.335")] * 3

        early_total = sum(
            cost.quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP,
            )
            for cost in costs
        )
        final_total = sum(costs).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        self.assertEqual(early_total, Decimal("1.02"))
        self.assertEqual(final_total, Decimal("1.01"))


if __name__ == "__main__":
    unittest.main()
