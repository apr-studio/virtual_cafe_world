ALTER TABLE recipes
ADD CONSTRAINT recipes_no_overlapping_effective_periods
EXCLUDE USING gist (
    product_id WITH =,
    tstzrange(effective_from, effective_to, '[)') WITH &&
)
WHERE (effective_from IS NOT NULL);