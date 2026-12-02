SELECT
    old_recipe.product_id,
    old_recipe.recipe_id AS old_recipe_id,
    old_recipe.version AS old_version,
    new_recipe.recipe_id AS new_recipe_id,
    new_recipe.version AS new_version,
    old_recipe.effective_from AS old_from,
    old_recipe.effective_to AS old_to,
    new_recipe.effective_from AS new_from,
    new_recipe.effective_to AS new_to
FROM recipes AS old_recipe
JOIN recipes AS new_recipe
    ON old_recipe.product_id = new_recipe.product_id
    AND old_recipe.recipe_id < new_recipe.recipe_id
WHERE
    old_recipe.effective_from IS NOT NULL -- 舊版有效期起始有值
    AND new_recipe.effective_from IS NOT NULL -- 新版效期起始有值
    AND (
        old_recipe.effective_to IS NULL  -- 舊版效期結束未設置 
        OR new_recipe.effective_from < old_recipe.effective_to -- 舊版效期結束 > 新版效期起始 (代表新版已經開始但舊版還沒結束)	
    )
    AND (
        new_recipe.effective_to IS NULL -- 新版效期結束未設置
        OR old_recipe.effective_from < new_recipe.effective_to -- 新版效期結束 > 舊版效期起始
    );