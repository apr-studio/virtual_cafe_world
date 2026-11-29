SELECT
    table_name,
    column_name,
    data_type,
    is_nullable,
    column_default,
    is_identity
FROM
    information_schema.columns
WHERE
    table_schema = 'public'
    AND table_name IN (
        'ingredients',
        'products',
        'purchases',
        'recipes',
        'recipe_items'
    )
ORDER BY
    table_name,
    ordinal_position;