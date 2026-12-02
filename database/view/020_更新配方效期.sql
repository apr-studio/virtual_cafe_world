UPDATE recipes
SET effective_from = TIMESTAMPTZ '2026-12-05 14:00:00+08'
WHERE recipe_id = 3;

