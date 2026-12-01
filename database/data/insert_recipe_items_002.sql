INSERT INTO recipe_items (
    recipe_id,
    ingredient_id,
    quantity
)
VALUES
    (3, 5, 20),
    (3, 6, 160),
    (3, 7, 8)
RETURNING
    recipe_item_id,
    recipe_id,
    ingredient_id,
    quantity;