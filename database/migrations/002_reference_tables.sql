
-- 002 - REFERENCE TABLES: authors


-- Table: authors

CREATE TABLE IF NOT EXISTS authors (
    author_id       SERIAL PRIMARY KEY,
    first_name      VARCHAR(100) NOT NULL,
    last_name       VARCHAR(100) NOT NULL,
    other_names     VARCHAR(150),
    date_of_birth   DATE,
    nationality     VARCHAR(100),
    gender          VARCHAR(20),
    short_bio       TEXT,
    website_url     VARCHAR(255),
    email           VARCHAR(150) UNIQUE,
    phone_number    VARCHAR(30),
    social_handle   VARCHAR(100),
    is_active       BOOLEAN NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
