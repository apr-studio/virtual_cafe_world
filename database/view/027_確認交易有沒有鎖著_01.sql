SELECT
    pid,
    usename,
    state,
    wait_event_type,
    wait_event,
    xact_start,
    query,
    pg_blocking_pids(pid) AS blocking_pids
FROM pg_stat_activity
WHERE datname = current_database()
  AND pid <> pg_backend_pid()
ORDER BY xact_start NULLS LAST;