SELECT
    p.name AS product_name,
    i.name AS ingredient_name,
    i.unit AS ingredient_unit,
    ri.quantity AS recipe_quantity,
    i.unit_cost AS ingredient_unit_cost,
    ri.quantity * i.unit_cost AS ingredient_cost,
    SUM(ri.quantity * i.unit_cost) OVER (
        PARTITION BY p.product_id
    ) AS total_material_cost -- 版本總價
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
ORDER BY
    p.product_id,
    i.ingredient_id;

-- 依 product_id 計算商品總價 (沒有考慮版本-在只有一版的情況下)