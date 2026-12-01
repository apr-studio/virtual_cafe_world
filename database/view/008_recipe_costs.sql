WITH recipe_costs AS (
    SELECT
        p.product_id,
        p.name AS product_name,
        r.recipe_id,
        r.name AS recipe_name,
        r.version,
        SUM(ri.quantity * i.unit_cost) AS total_material_cost
    FROM products AS p
    JOIN recipes AS r
        ON p.product_id = r.product_id
    JOIN recipe_items AS ri
        ON r.recipe_id = ri.recipe_id
    JOIN ingredients AS i
        ON ri.ingredient_id = i.ingredient_id
    GROUP BY
        p.product_id,
        p.name,
        r.recipe_id,
        r.name,
        r.version
)
-- 計算商品總成本

SELECT
    old_recipe.product_name,
    old_recipe.version AS old_version,
    new_recipe.version AS new_version,
    old_recipe.total_material_cost AS old_cost,
    new_recipe.total_material_cost AS new_cost,
    new_recipe.total_material_cost
        - old_recipe.total_material_cost AS cost_difference
FROM recipe_costs AS old_recipe
JOIN recipe_costs AS new_recipe
    ON old_recipe.product_id = new_recipe.product_id -- 相同商品
    AND new_recipe.version > old_recipe.version -- 不同版本
WHERE old_recipe.product_id = 2     -- 指定商品
ORDER BY
    old_recipe.version,
    new_recipe.version;

-- 比較商品不同版本成本差額