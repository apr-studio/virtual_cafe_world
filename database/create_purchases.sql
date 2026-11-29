CREATE TABLE purchases (
    purchase_id INTEGER
        GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    ingredient_id INTEGER
        NOT NULL
        REFERENCES ingredients(ingredient_id),

    quantity NUMERIC(10,2)
        NOT NULL
        CHECK (quantity > 0),

    unit_cost NUMERIC(10,2)
        NOT NULL
        CHECK (unit_cost >= 0),

    purchase_date DATE
        NOT NULL
);