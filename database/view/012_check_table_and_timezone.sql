-- 1. 查看目前資料庫時區
SHOW TIME ZONE;

-- 2. 查看 recipes 的欄位定義
SELECT
    column_name,
    data_type,
    is_nullable,
    column_default
FROM information_schema.columns
WHERE table_name = 'recipes'
ORDER BY ordinal_position;

-- 3. 查看目前配方資料
SELECT
    recipe_id,
    product_id,
    name,
    version
FROM recipes
ORDER BY product_id, version;