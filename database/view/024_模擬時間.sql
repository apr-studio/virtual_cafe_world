WITH simulation_clock AS (
    SELECT TIMESTAMPTZ '2026-12-05 14:30:00+08'
        AS simulated_at
)
SELECT simulated_at
FROM simulation_clock;