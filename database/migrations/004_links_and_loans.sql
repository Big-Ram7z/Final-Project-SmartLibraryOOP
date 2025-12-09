
-- 004 - LINK TABLES & TRANSACTIONS:
--       book_authors, book_club_members, loans


-- Table: book_authors  (Books <-> Authors)

CREATE TABLE IF NOT EXISTS book_authors (
    book_author_id    SERIAL PRIMARY KEY,
    book_id           INT NOT NULL REFERENCES books(book_id),
    author_id         INT NOT NULL REFERENCES authors(author_id),
    is_primary_author BOOLEAN NOT NULL DEFAULT FALSE,
    contribution_type VARCHAR(50),
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at        TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_book_author UNIQUE (book_id, author_id)
);


-- Table: book_club_members (BookClubs <-> Members)

CREATE TABLE IF NOT EXISTS book_club_members (
    book_club_member_id  SERIAL PRIMARY KEY,
    book_club_id         INT NOT NULL REFERENCES book_clubs(book_club_id),
    member_id            INT NOT NULL REFERENCES members(member_id),
    joined_at            DATE NOT NULL,
    left_at              DATE,
    is_club_admin        BOOLEAN NOT NULL DEFAULT FALSE,
    membership_status    VARCHAR(20) NOT NULL DEFAULT 'Active',
    notes                TEXT,
    created_at           TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at           TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_book_club_member UNIQUE (book_club_id, member_id, membership_status)
);

-- Table: loans

CREATE TABLE IF NOT EXISTS loans (
    loan_id                 SERIAL PRIMARY KEY,
    member_id               INT NOT NULL REFERENCES members(member_id),
    book_id                 INT NOT NULL REFERENCES books(book_id),
    issued_by_user_id       INT NOT NULL REFERENCES users(user_id),
    received_by_user_id     INT REFERENCES users(user_id),
    loan_date               DATE NOT NULL,
    due_date                DATE NOT NULL,
    return_date             DATE,
    status                  VARCHAR(20) NOT NULL DEFAULT 'Borrowed',
    renewal_count           INT NOT NULL DEFAULT 0,
    max_renewals_allowed    INT NOT NULL DEFAULT 2,
    fine_amount             NUMERIC(10,2) NOT NULL DEFAULT 0,
    fine_paid_amount        NUMERIC(10,2) NOT NULL DEFAULT 0,
    fine_outstanding_amount NUMERIC(10,2) NOT NULL DEFAULT 0,
    fine_status             VARCHAR(20) NOT NULL DEFAULT 'None',
    lost_reported_date      DATE,
    notes                   TEXT,
    created_at              TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Later we’ll add:
--  - functions (e.g. calculate_due_date)
--  - triggers (auto-update available_copies, enforce max loans, set status to 'Overdue')
--  - views (overdue_loans_view, active_loans_view, etc.)
