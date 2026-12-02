WITH simulation_clock AS (
    SELECT TIMESTAMPTZ '2026-12-03 10:00:00+08'
        AS simulated_at
)
SELECT
    r.recipe_id,
    r.product_id,
    r.name,
    r.version,
    r.effective_from,
    r.effective_to,
    sc.simulated_at
FROM recipes AS r
CROSS JOIN simulation_clock AS sc
WHERE r.product_id = 2
  AND r.effective_from <= sc.simulated_at
  AND (
      r.effective_to IS NULL
      OR sc.simulated_at < r.effective_to
  );