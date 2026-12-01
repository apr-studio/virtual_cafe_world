SELECT
    p.name AS product_name,
    i.name AS ingredient_name, -- 原料名稱
    i.unit AS ingredient_unit, -- 原料單位
    ri.quantity AS recipe_quantity, -- 配方使用數量
    i.unit_cost AS ingredient_unit_cost, -- 原料單位成本
    ri.quantity * i.unit_cost AS ingredient_cost -- 配方使用成本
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

-- 查看每版商品配方細項