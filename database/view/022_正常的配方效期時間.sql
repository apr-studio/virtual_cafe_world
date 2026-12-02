BEGIN;

UPDATE recipes
SET effective_to = TIMESTAMPTZ '2026-12-05 14:30:00+08'
WHERE recipe_id = 2;

UPDATE recipes
SET effective_from = TIMESTAMPTZ '2026-12-05 14:30:00+08'
WHERE recipe_id = 3;

SELECT
    recipe_id,
    product_id,
    version,
    effective_from,
    effective_to
FROM recipes
WHERE product_id = 2
ORDER BY version;

ROLLBACK;