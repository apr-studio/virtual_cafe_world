INSERT INTO recipes (
    product_id,
    name,
    version
)
VALUES (
    2,
    '拿鐵第二版測試配方',
    2
)
RETURNING
    recipe_id,
    product_id,
    name,
    version;