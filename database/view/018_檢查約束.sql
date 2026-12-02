SELECT
    conname,
    contype,
    pg_get_constraintdef(oid) AS constraint_definition
FROM pg_constraint
WHERE conrelid = 'recipes'::regclass
  AND conname = 'recipes_no_overlapping_effective_periods';