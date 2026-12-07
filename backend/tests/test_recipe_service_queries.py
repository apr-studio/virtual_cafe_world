import unittest
from datetime import datetime, timezone
from decimal import Decimal
from unittest.mock import MagicMock, Mock

from recipe_service import (
    RECIPE_DETAILS_QUERY,
    RECIPE_QUERY,
    get_effective_recipe,
    get_recipe_details,
)


class TestRecipeServiceQueries(unittest.TestCase):
    def make_connection(self, fetch_result):
        cursor = Mock()
        cursor.fetchone.return_value = fetch_result
        cursor.fetchall.return_value = fetch_result
        cursor_context = MagicMock()
        cursor_context.__enter__.return_value = cursor
        cursor_context.__exit__.return_value = False

        connection = Mock()
        connection.cursor.return_value = cursor_context
        return connection, cursor

    def test_get_effective_recipe_executes_parameters_and_returns_row(self):
        simulated_at = datetime(2026, 12, 5, 14, 30, tzinfo=timezone.utc)
        row = {
            "recipe_id": 7,
            "product_id": 2,
            "name": "Latte",
            "version": 3,
        }
        connection, cursor = self.make_connection(row)

        result = get_effective_recipe(connection, product_id=2, simulated_at=simulated_at)

        connection.cursor.assert_called_once()
        cursor.execute.assert_called_once_with(
            RECIPE_QUERY,
            (2, simulated_at, simulated_at),
        )
        cursor.fetchone.assert_called_once_with()
        self.assertEqual(result, row)

    def test_get_effective_recipe_returns_none_when_missing(self):
        connection, cursor = self.make_connection(None)

        result = get_effective_recipe(
            connection,
            product_id=999,
            simulated_at=datetime(2026, 12, 5, tzinfo=timezone.utc),
        )

        self.assertIsNone(result)
        cursor.fetchone.assert_called_once_with()

    def test_get_recipe_details_executes_recipe_id_and_returns_rows(self):
        details = [
            {
                "recipe_id": 7,
                "recipe_name": "Latte",
                "version": 3,
                "ingredient_id": 11,
                "ingredient_name": "Milk",
                "quantity": Decimal("0.20"),
                "unit": "L",
                "unit_cost": Decimal("35.00"),
            }
        ]
        connection, cursor = self.make_connection(details)

        result = get_recipe_details(connection, recipe_id=7)

        cursor.execute.assert_called_once_with(RECIPE_DETAILS_QUERY, (7,))
        cursor.fetchall.assert_called_once_with()
        self.assertEqual(result, details)

    def test_get_recipe_details_returns_empty_list(self):
        connection, cursor = self.make_connection([])

        result = get_recipe_details(connection, recipe_id=404)

        self.assertEqual(result, [])
        cursor.fetchall.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
