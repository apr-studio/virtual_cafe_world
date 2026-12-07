import unittest
from decimal import Decimal
from recipe_service import (
    calculate_gross_profit,
    calculate_gross_margin_rate,
    calculate_recipe_cost
)   

class TestRecipeCalculations(unittest.TestCase):
    SELLING_PRICE = "85.00"
    INGREDIENT_COST = "32.4056"
    GROSS_PROFIT = "52.5944"
    ZERO_PRICE = "0.00"
    PERCENTAGE = "100"

    def test_gross_profit(self):
        """測試毛利計算"""
        selling_price = Decimal(self.SELLING_PRICE)
        ingredient_cost = Decimal(self.INGREDIENT_COST)

        gross_profit = calculate_gross_profit(
            selling_price,
            ingredient_cost
        )

        self.assertEqual(
            gross_profit,
            Decimal(self.GROSS_PROFIT)
        )

        self.assertIsInstance(
            gross_profit,
            Decimal
        )

    def test_gross_profit_negative_cost(self):
        """測試毛利計算時，若原料成本大於商品售價，毛利應為負數"""
        selling_price = Decimal(self.SELLING_PRICE)
        ingredient_cost = Decimal("95.00")

        gross_profit = calculate_gross_profit(
            selling_price,
            ingredient_cost
        )

        self.assertEqual(
            gross_profit,
            Decimal("-10.00")
        )

        self.assertIsInstance(
            gross_profit,
            Decimal
        )

    def test_gross_margin_rate(self):
        """測試毛利率計算"""
        selling_price = Decimal(self.SELLING_PRICE)
        gross_profit = Decimal(self.GROSS_PROFIT)

        gross_margin_rate = calculate_gross_margin_rate(
            selling_price,
            gross_profit
        )

        self.assertEqual(
            gross_margin_rate,
            gross_profit / selling_price * Decimal(self.PERCENTAGE)
        )

        self.assertIsInstance(
            gross_margin_rate,
            Decimal
        )

    def test_gross_margin_rate_zero_price(self):
        """測試毛利率計算時，若商品售價為 0，應拋出 ValueError"""
        with self.assertRaises(ValueError):
            calculate_gross_margin_rate(
                Decimal(self.ZERO_PRICE),
                Decimal(self.GROSS_PROFIT)
            )

    def test_gross_margin_rate_negative_price(self):
        """測試毛利率計算時，若商品售價為負數，應拋出 ValueError"""
        with self.assertRaises(ValueError):
            calculate_gross_margin_rate(
                Decimal("-10.00"),
                Decimal(self.GROSS_PROFIT)
            )

    def test_gross_margin_rate_negative_profit(self):
        """測試毛利率計算結果為負數"""
        selling_price = Decimal(self.SELLING_PRICE)
        gross_profit = Decimal("-10.00")
        
        gross_margin_rate = calculate_gross_margin_rate(
            selling_price,
            gross_profit
        )

        self.assertEqual(gross_margin_rate, 
            gross_profit / selling_price * Decimal(self.PERCENTAGE)
        )
        self.assertIsInstance(
            gross_margin_rate,
            Decimal
        )

    def test_gross_margin_rate_over_one_hundred_percent(self):
        """毛利大於售價時，毛利率應大於 100%"""
        gross_margin_rate = calculate_gross_margin_rate(
            Decimal("50.00"),
            Decimal("75.00")
        )

        self.assertEqual(gross_margin_rate, Decimal("150"))

    def test_gross_margin_rate_zero_price_error_message(self):
        """零售價例外應提供明確訊息"""
        with self.assertRaisesRegex(
            ValueError,
            "商品售價必須大於 0"
        ):
            calculate_gross_margin_rate(
                Decimal(self.ZERO_PRICE),
                Decimal(self.GROSS_PROFIT)
            )

    def test_gross_margin_rate_zero_profit(self):
        """測試毛利率計算結果為 0"""
        selling_price = Decimal(self.SELLING_PRICE)
        gross_profit = Decimal(self.ZERO_PRICE)

        gross_margin_rate = calculate_gross_margin_rate(
            selling_price,
            gross_profit
        )

        self.assertEqual(gross_margin_rate, Decimal(self.ZERO_PRICE))
        self.assertIsInstance(
            gross_margin_rate,
            Decimal
        )

    def test_gross_profit_zero_result(self):
        """測試毛利計算結果為 0"""
        selling_price = Decimal(self.SELLING_PRICE)
        ingredient_cost = Decimal(self.SELLING_PRICE)

        gross_profit = calculate_gross_profit(
            selling_price,
            ingredient_cost
        )

        self.assertEqual(
            gross_profit,
            Decimal(self.ZERO_PRICE)
        )

        self.assertIsInstance(
            gross_profit,
            Decimal
        )

    def test_calculate_recipe_cost(self):
        """計算配方成本"""
        details = [
            {
                "quantity": Decimal("20.00"),
                "unit_cost": Decimal("0.80")
            }, 
            {
                "quantity": Decimal("8.00"),
                "unit_cost": Decimal("1.50")
            }, 
            {
                "quantity": Decimal("10.00"),
                "unit_cost": Decimal("3.20")
            }
        ]

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal("60.00")
        )

        self.assertIsInstance(
            total_cost,
            Decimal
        )

    def test_calculate_recipe_cost_empty_details(self):
        """計算配方成本時，若配方明細為空，應回傳 0"""
        details = []

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal(self.ZERO_PRICE)
        )

        self.assertIsInstance(
            total_cost,
            Decimal
        )

    def test_calculate_recipe_cost_missing_quantity(self):
        """測試計算配方成本時，若有缺少用量的原料，應拋出 KeyError"""
        details = [
            {
                "unit_cost": Decimal("1.00"),
            }
        ]

        with self.assertRaises(KeyError):
            calculate_recipe_cost(details)

    def test_calculate_recipe_cost_missing_unit_cost(self):
        """測試計算配方成本時，若缺少原料單位成本，應拋出 KeyError"""
        details = [
            {
                "quantity": Decimal("10.00")
            }
        ]

        with self.assertRaises(KeyError):
            calculate_recipe_cost(details)

    def test_calculate_recipe_cost_zero_quantity(self):
        """測試計算配方成本時，若有原料用量為 0，應回傳 0"""
        details = [
            {
                "quantity": Decimal("0.00"),
                "unit_cost": Decimal("1.00")
            }
        ]

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal(self.ZERO_PRICE)
        )

        self.assertIsInstance(
            total_cost,
            Decimal
        )   

    def test_calculate_recipe_cost_zero_unit_cost(self):
        """測試計算配方成本時，若有原料單位成本為 0，應回傳 0"""
        details = [
            {
                "quantity": Decimal("10.00"),
                "unit_cost": Decimal("0.00")
            }
        ]

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal(self.ZERO_PRICE)
        )

        self.assertIsInstance(
            total_cost,
            Decimal
        )   

    def test_calculate_recipe_cost_negative_quantity(self):
        """測試計算配方成本時，若有原料用量為負數，應回傳負數成本"""
        details = [
            {
                "quantity": Decimal("-2.00"),
                "unit_cost": Decimal("1.00")
            }
        ]

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal("-2.00")
        )
        self.assertIsInstance(
            total_cost,
            Decimal
        )

    def test_calculate_recipe_cost_negative_unit_cost(self):
        """測試計算配方成本時，若有原料單位成本為負數，應回傳負數成本"""
        details = [
            {
                "quantity": Decimal("2.00"),
                "unit_cost": Decimal("-1.00")
            }
        ]

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal("-2.00")
        )
        self.assertIsInstance(
            total_cost,
            Decimal
        )

    def test_calculate_recipe_cost_multiple_details(self):
        """測試多筆原料明細是否正確加總成本"""
        details = [
            {
                "quantity": Decimal("5.00"),
                "unit_cost": Decimal("2.00")
            },
            {
                "quantity": Decimal("3.00"),
                "unit_cost": Decimal("4.00")
            },
            {
                "quantity": Decimal("2.00"),
                "unit_cost": Decimal("1.50")
            }
        ]

        total_cost = calculate_recipe_cost(details)

        self.assertEqual(
            total_cost,
            Decimal("25.00")
        )
        self.assertIsInstance(
            total_cost,
            Decimal
        )