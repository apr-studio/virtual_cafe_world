CREATE TABLE recipe_items (
    recipe_item_id INTEGER
        GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,
    recipe_id INTEGER
        NOT NULL
        REFERENCES recipes(recipe_id),
    ingredient_id INTEGER
        NOT NULL
        REFERENCES ingredients(ingredient_id),
    quantity NUMERIC(10,2)
        NOT NULL
        CHECK (quantity > 0)
);