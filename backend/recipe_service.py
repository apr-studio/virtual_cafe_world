from datetime import datetime
from decimal import Decimal
from typing import TypedDict

import psycopg
from psycopg.rows import dict_row

RECIPE_QUERY = """
    SELECT
        recipe_id,
        product_id,
        name,
        version,
        effective_from,
        effective_to
    FROM recipes
    WHERE product_id = %s
      AND effective_from <= %s
      AND (
          effective_to IS NULL
          OR %s < effective_to
      )
    LIMIT 1
"""

# 查詢配方明細時使用物件列映射，方便取得具名欄位。
RECIPE_DETAILS_QUERY = """
    SELECT
        r.recipe_id,
        r.name AS recipe_name,
        r.version,
        i.ingredient_id,
        i.name AS ingredient_name,
        ri.quantity,
        i.unit,
        i.unit_cost
    FROM recipes AS r
    JOIN recipe_items AS ri
        ON r.recipe_id = ri.recipe_id
    JOIN ingredients AS i
        ON ri.ingredient_id = i.ingredient_id
    WHERE r.recipe_id = %s
"""


class RecipeDetail(TypedDict):
    """配方明細中的單一原料資料型別。"""
    recipe_id: int
    recipe_name: str
    version: int
    ingredient_id: int
    ingredient_name: str
    quantity: Decimal
    unit: str
    unit_cost: Decimal


def get_effective_recipe(
    conn: psycopg.Connection,
    product_id: int,
    simulated_at: datetime,
) -> dict[str, object] | None:
    """取得指定商品在指定時間點的有效配方"""
    with conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute(RECIPE_QUERY, (product_id, simulated_at, simulated_at))
        return cursor.fetchone()


def get_recipe_details(
    conn: psycopg.Connection,
    recipe_id: int,
) -> list[RecipeDetail]:
    """取得配方明細，包含原料資訊與用量"""
    with conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute(RECIPE_DETAILS_QUERY, (recipe_id,))
        return cursor.fetchall()


def calculate_recipe_cost(details: list[RecipeDetail]) -> Decimal:
    """計算配方原料成本"""
    total_cost = Decimal("0")

    # 使用 Decimal 逐項計算，避免浮點數帶來的金額誤差。
    for item in details:
        ingredient_cost = item["quantity"] * item["unit_cost"]
        total_cost += ingredient_cost

    return total_cost


def calculate_gross_profit(
    selling_price: Decimal,
    ingredient_cost: Decimal,
) -> Decimal:
    """計算毛利"""
    return selling_price - ingredient_cost


def calculate_gross_margin_rate(
    selling_price: Decimal,
    gross_profit: Decimal,
) -> Decimal:
    """計算毛利率"""
    if selling_price <= Decimal("0"):
        raise ValueError("商品售價必須大於 0")

    return (gross_profit / selling_price) * Decimal("100")

