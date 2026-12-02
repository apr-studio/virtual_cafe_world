UPDATE recipes
SET effective_from = TIMESTAMPTZ '2026-12-01 00:00:00+08'
WHERE
    (product_id = 1 AND version = 1)
    OR
    (product_id = 2 AND version = 1)
RETURNING
    recipe_id,
    product_id,
    name,
    version,
    effective_from,
    effective_to;