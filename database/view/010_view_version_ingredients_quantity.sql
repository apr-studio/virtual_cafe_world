WITH old_items AS (
    SELECT
        ri.ingredient_id,
        i.name AS ingredient_name,
        ri.quantity,
        i.unit
    FROM recipes AS r
    JOIN recipe_items AS ri
        ON r.recipe_id = ri.recipe_id
    JOIN ingredients AS i
        ON ri.ingredient_id = i.ingredient_id
    WHERE r.product_id = 2 -- 指定商品
        AND r.version = 1 -- 指定第一版本
),
new_items AS (
    SELECT
        ri.ingredient_id,
        i.name AS ingredient_name,
        ri.quantity,
        i.unit
    FROM recipes AS r
    JOIN recipe_items AS ri
        ON r.recipe_id = ri.recipe_id
    JOIN ingredients AS i
        ON ri.ingredient_id = i.ingredient_id
    WHERE r.product_id = 2
        AND r.version = 2 -- 指定第二版本
)
SELECT
    COALESCE(
        old_items.ingredient_id, -- a
        new_items.ingredient_id -- b
    ) AS ingredient_id, -- 回傳第一個不是NUll的值

    COALESCE(
        old_items.ingredient_name,
        new_items.ingredient_name
    ) AS ingredient_name,

    old_items.quantity AS old_quantity,
    new_items.quantity AS new_quantity,

    COALESCE(new_items.quantity, 0) -- 0 表示該版本沒有使用該原料
        - COALESCE(old_items.quantity, 0)
        AS quantity_difference,

    COALESCE(old_items.unit, new_items.unit) AS unit

FROM old_items
FULL OUTER JOIN new_items
    ON old_items.ingredient_id = new_items.ingredient_id

ORDER BY ingredient_id;


-- 相同商品指定第一、二版本作為 old_items 、 new_items
-- 計算配方使用數量差額
-- 即使其中一個版本缺少某種原料，查詢仍能保留該筆資料
-- JOIN (INNER JOIN) 交集
-- FULL OUTER JOIN 聯集
-- LEFT JOIN 左差集
-- RIGHT JOIN 右差集
