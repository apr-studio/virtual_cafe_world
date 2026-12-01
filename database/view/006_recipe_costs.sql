WITH recipe_costs AS (
    SELECT
        p.name AS product_name,
        r.recipe_id,
        r.name AS recipe_name,
        r.version,
        SUM(ri.quantity * i.unit_cost) AS total_material_cost
    FROM
        products AS p
    JOIN
        recipes AS r
        ON p.product_id = r.product_id
    JOIN
        recipe_items AS ri
        ON r.recipe_id = ri.recipe_id
    JOIN
        ingredients AS i
        ON ri.ingredient_id = i.ingredient_id
    GROUP BY
        p.product_id,
        p.name,
        r.recipe_id,
        r.name,
        r.version
)
SELECT *
FROM recipe_costs
ORDER BY
    product_name,
    version;

-- 用 CTE 建立暫存表

-- 計算商品總成本