SELECT
    p.name AS product_name,
    r.name AS recipe_name,
    i.name AS ingredient_name,
    ri.quantity AS recipe_quantity,
    pu.quantity AS purchase_quantity,
    pu.unit_cost AS purchase_unit_cost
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
LEFT JOIN
    purchases AS pu
    ON i.ingredient_id = pu.ingredient_id
ORDER BY
    p.product_id,
    i.ingredient_id;