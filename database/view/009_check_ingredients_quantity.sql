SELECT
    i.name AS ingredient_name,
    old_item.quantity AS old_quantity,
    new_item.quantity AS new_quantity,
    new_item.quantity - old_item.quantity AS quantity_difference,
    i.unit
FROM recipes AS old_recipe
JOIN recipe_items AS old_item
    ON old_recipe.recipe_id = old_item.recipe_id
JOIN recipes AS new_recipe
    ON new_recipe.product_id = old_recipe.product_id --相同商品
    AND new_recipe.version = 2 --第二版
JOIN recipe_items AS new_item
    ON new_item.recipe_id = new_recipe.recipe_id
    AND new_item.ingredient_id = old_item.ingredient_id --原料對比
JOIN ingredients AS i
    ON i.ingredient_id = old_item.ingredient_id --取得原料資訊
WHERE old_recipe.product_id = 2 --指定查看商品
    AND old_recipe.version = 1  --第一版
ORDER BY old_item.ingredient_id;

-- 比較商品配方使用數量