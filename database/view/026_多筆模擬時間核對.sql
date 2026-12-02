WITH simulation_clock AS (
    SELECT simulated_at
    FROM (
        VALUES
            (TIMESTAMPTZ '2026-12-05 14:29:59+08'),
            (TIMESTAMPTZ '2026-12-05 14:30:00+08'),
            (TIMESTAMPTZ '2026-12-05 14:30:01+08')
    ) AS t(simulated_at)
)
SELECT
    sc.simulated_at,
    r.recipe_id,
    r.name,
    r.version
FROM simulation_clock AS sc
JOIN recipes AS r
    ON r.product_id = 2
    AND r.effective_from <= sc.simulated_at
    AND (
        r.effective_to IS NULL
        OR sc.simulated_at < r.effective_to
    )
ORDER BY sc.simulated_at;