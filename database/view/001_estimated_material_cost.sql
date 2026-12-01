SELECT
    p.name AS product_name,
    SUM(ri.quantity * i.unit_cost) AS estimated_material_cost -- 使用數量 x 單價成本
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
    p.name
ORDER BY
    p.product_id;

-- 查看商品成本