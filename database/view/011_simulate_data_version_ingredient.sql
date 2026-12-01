WITH old_items AS (
    SELECT *
    FROM (
        VALUES
            (5, '咖啡豆', 18.00::NUMERIC, 'g'),
            (6, '牛奶', 180.00::NUMERIC, 'ml'),
            (7, '砂糖', 10.00::NUMERIC, 'g')
    ) AS t(ingredient_id, ingredient_name, quantity, unit)
),
new_items AS (
    SELECT *
    FROM (
        VALUES
            (5, '咖啡豆', 20.00::NUMERIC, 'g'),
            (6, '牛奶', 160.00::NUMERIC, 'ml'),
            (8, '焦糖醬', 15.00::NUMERIC, 'ml')
    ) AS t(ingredient_id, ingredient_name, quantity, unit)
)
SELECT
    COALESCE(old_items.ingredient_id, new_items.ingredient_id)
        AS ingredient_id,

    COALESCE(old_items.ingredient_name, new_items.ingredient_name)
        AS ingredient_name,

    old_items.quantity AS old_quantity,
    new_items.quantity AS new_quantity,

    COALESCE(new_items.quantity, 0)
        - COALESCE(old_items.quantity, 0)
        AS quantity_difference,

    COALESCE(old_items.unit, new_items.unit) AS unit

FROM old_items
FULL OUTER JOIN new_items
    ON old_items.ingredient_id = new_items.ingredient_id

ORDER BY ingredient_id;

-- 模擬資料