-- ==========================================
-- 001 - CORE TABLES: roles, users

-- ======================
-- Table: roles
-- ======================
CREATE TABLE IF NOT EXISTS roles (
    role_id             SERIAL PRIMARY KEY,
    role_name           VARCHAR(50) NOT NULL UNIQUE,
    description         TEXT,
    can_manage_books    BOOLEAN NOT NULL DEFAULT FALSE,
    can_manage_members  BOOLEAN NOT NULL DEFAULT FALSE,
    can_manage_loans    BOOLEAN NOT NULL DEFAULT FALSE,
    can_manage_book_clubs BOOLEAN NOT NULL DEFAULT FALSE,
    can_manage_users    BOOLEAN NOT NULL DEFAULT FALSE,
    can_run_reports     BOOLEAN NOT NULL DEFAULT FALSE,
    is_system_role      BOOLEAN NOT NULL DEFAULT FALSE,
    created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Table: users

CREATE TABLE IF NOT EXISTS users (
    user_id                 SERIAL PRIMARY KEY,
    role_id                 INT NOT NULL REFERENCES roles(role_id),
    member_id               INT,       -- will link logically to members later
    username                VARCHAR(50) NOT NULL UNIQUE,
    password_hash           VARCHAR(255) NOT NULL,
    password_salt           VARCHAR(255),
    email                   VARCHAR(150) NOT NULL UNIQUE,
    phone_number            VARCHAR(30),
    status                  VARCHAR(20) NOT NULL DEFAULT 'Active',
    last_login_at           TIMESTAMPTZ,
    last_failed_login_at    TIMESTAMPTZ,
    failed_login_attempts   INT NOT NULL DEFAULT 0,
    password_last_changed_at TIMESTAMPTZ,
    must_change_password    BOOLEAN NOT NULL DEFAULT FALSE,
    created_by_user_id      INT,   -- optional: admin who created this user
    created_at              TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

