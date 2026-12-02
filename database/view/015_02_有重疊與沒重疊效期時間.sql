SELECT
    tstzrange(
        TIMESTAMPTZ '2026-12-01 00:00:00+08',
        TIMESTAMPTZ '2026-12-05 14:30:00+08',
        '[)'
    )
    &&
    tstzrange(
        TIMESTAMPTZ '2026-12-05 14:30:00+08',
        NULL,
        '[)'
    ) AS adjacent_overlap,

    tstzrange(
        TIMESTAMPTZ '2026-12-01 00:00:00+08',
        TIMESTAMPTZ '2026-12-06 00:00:00+08',
        '[)'
    )
    &&
    tstzrange(
        TIMESTAMPTZ '2026-12-05 14:30:00+08',
        NULL,
        '[)'
    ) AS actual_overlap;