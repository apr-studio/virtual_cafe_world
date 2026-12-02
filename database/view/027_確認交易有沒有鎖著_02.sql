SELECT
    pid,
    state,
    xact_start,
    state_change,
    query
FROM pg_stat_activity
WHERE datname = current_database()
  AND xact_start IS NOT NULL
ORDER BY xact_start;