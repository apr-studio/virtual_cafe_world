SELECT
    r.recipe_id,
    r.version,
    p.name AS product_name,
    i.name AS ingredient_name,
    ri.quantity,
    i.unit,
    i.unit_cost
FROM recipes AS r
JOIN products AS p
    ON r.product_id = p.product_id
JOIN recipe_items AS ri
    ON r.recipe_id = ri.recipe_id
JOIN ingredients AS i
    ON ri.ingredient_id = i.ingredient_id
WHERE r.product_id = 2
ORDER BY
    r.version,
    i.ingredient_id;

-- 比較商品版本