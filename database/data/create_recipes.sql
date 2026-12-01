CREATE TABLE recipes (
    recipe_id INTEGER
        GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,
    product_id INTEGER
        NOT NULL
        REFERENCES products(product_id),
    name VARCHAR(100)
        NOT NULL,
    version INTEGER
        NOT NULL
        CHECK (version > 0),
    UNIQUE (product_id, version)
);