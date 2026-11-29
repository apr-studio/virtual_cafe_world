CREATE TABLE products (
    product_id INTEGER
        GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    name VARCHAR(100)
        NOT NULL,

    selling_price NUMERIC(10,2)
        NOT NULL
        CHECK (selling_price >= 0),

    is_available BOOLEAN
        NOT NULL
        DEFAULT TRUE
);