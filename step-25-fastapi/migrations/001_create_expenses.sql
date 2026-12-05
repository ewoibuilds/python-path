CREATE TABLE IF NOT EXISTS expenses (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    spent_on DATE NOT NULL,
    category VARCHAR(40) NOT NULL,
    description VARCHAR(200) NOT NULL,
    amount_kes NUMERIC(12, 2) NOT NULL CHECK (amount_kes > 0)
);
