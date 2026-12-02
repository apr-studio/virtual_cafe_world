SELECT
    tstzrange(
        '2026-12-01 00:00:00+08',
        '2026-12-05 14:30:00+08',
        '[)'
    )
    &&
    tstzrange(
        '2026-12-05 14:30:00+08',
        NULL,
        '[)'
    ) AS has_overlap;