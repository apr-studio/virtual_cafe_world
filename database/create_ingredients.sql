CREATE TABLE ingredients (
    ingredient_id INTEGER
        GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    name VARCHAR(100)
        NOT NULL,

    unit VARCHAR(20)
        NOT NULL,

    unit_cost NUMERIC(10,2)
        NOT NULL
        CHECK (unit_cost >= 0),

    is_available BOOLEAN
        NOT NULL
        DEFAULT TRUE
);