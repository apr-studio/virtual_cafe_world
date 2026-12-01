SELECT
    p.name AS product_name,
    r.name AS recipe_name,
    r.version,
    i.name AS ingredient_name,
    ri.quantity AS recipe_quantity,
    i.unit_cost AS ingredient_unit_cost,
    ri.quantity * i.unit_cost AS ingredient_cost,
    SUM(ri.quantity * i.unit_cost) OVER (
        PARTITION BY r.recipe_id  -- 依照 配方id 做切割
    ) AS total_material_cost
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
WHERE
    r.version = 1
ORDER BY
    p.product_id,
    i.ingredient_id;

-- 計算版本一商品總價