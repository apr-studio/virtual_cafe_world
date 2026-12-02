ALTER TABLE recipes
ADD CONSTRAINT recipes_valid_effective_period
CHECK (
    (effective_from IS NULL AND effective_to IS NULL)
    OR
    (
        effective_from IS NOT NULL
        AND
        (
            effective_to IS NULL
            OR effective_to > effective_from
        )
    )
);