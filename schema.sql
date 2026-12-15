CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE IF NOT EXISTS products (
    barcode     TEXT PRIMARY KEY,
    name        TEXT NOT NULL CHECK (name <> ''),
    price_cents INTEGER NOT NULL CHECK (price_cents > 0),
    active      BOOLEAN NOT NULL DEFAULT TRUE
);

ALTER TABLE products
ADD COLUMN IF NOT EXISTS embedding vector(384);