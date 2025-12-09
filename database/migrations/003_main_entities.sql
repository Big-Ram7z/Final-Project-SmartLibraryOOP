
-- 003 - MAIN ENTITIES: books, members, book_clubs

-- Table: books
CREATE TABLE IF NOT EXISTS books (
    book_id              SERIAL PRIMARY KEY,
    title                VARCHAR(255) NOT NULL,
    subtitle             VARCHAR(255),
    isbn_13              VARCHAR(13) UNIQUE,
    isbn_10              VARCHAR(10) UNIQUE,
    edition              VARCHAR(50),
    publication_year     INT CHECK (publication_year > 0),
    publication_date     DATE,
    language             VARCHAR(50),
    summary              TEXT,
    keywords             TEXT,
    total_copies         INT NOT NULL CHECK (total_copies >= 0),
    available_copies     INT NOT NULL CHECK (available_copies >= 0),
    shelf_location       VARCHAR(50),
    call_number          VARCHAR(50),
    format               VARCHAR(30),
    page_count           INT CHECK (page_count >= 0),
    cover_image_url      VARCHAR(255),
    added_by_user_id     INT REFERENCES users(user_id),
    date_added           DATE NOT NULL DEFAULT CURRENT_DATE,
    last_inventory_check DATE,
    is_reference_only    BOOLEAN NOT NULL DEFAULT FALSE,
    is_archived          BOOLEAN NOT NULL DEFAULT FALSE,
    condition            VARCHAR(30),
    replacement_cost     NUMERIC(10,2) CHECK (replacement_cost >= 0),
    created_at           TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at           TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Table: members
CREATE TABLE IF NOT EXISTS members (
    member_id               SERIAL PRIMARY KEY,
    student_id              VARCHAR(50) NOT NULL UNIQUE,
    first_name              VARCHAR(100) NOT NULL,
    last_name               VARCHAR(100) NOT NULL,
    other_names             VARCHAR(150),
    date_of_birth           DATE,
    gender                  VARCHAR(20),
    email                   VARCHAR(150) NOT NULL UNIQUE,
    phone_number            VARCHAR(30) NOT NULL,
    alternate_phone         VARCHAR(30),
    address_line1           VARCHAR(255),
    address_line2           VARCHAR(255),
    city                    VARCHAR(100),
    country                 VARCHAR(100),
    faculty                 VARCHAR(150),
    department              VARCHAR(150),
    programme               VARCHAR(150),
    level_of_study          VARCHAR(50),
    enrolment_year          INT,
    graduation_year         INT,
    membership_start_date   DATE NOT NULL,
    membership_expiry_date  DATE,
    membership_status       VARCHAR(20) NOT NULL DEFAULT 'Active',
    max_allowed_loans       INT NOT NULL DEFAULT 3 CHECK (max_allowed_loans >= 0),
    current_loans_count     INT NOT NULL DEFAULT 0 CHECK (current_loans_count >= 0),
    total_loans_ever        INT NOT NULL DEFAULT 0,
    total_fines_paid        NUMERIC(10,2) NOT NULL DEFAULT 0,
    outstanding_fines       NUMERIC(10,2) NOT NULL DEFAULT 0,
    notes                   TEXT,
    created_by_user_id      INT,    -- kept as INT to avoid circular FK complexity
    created_at              TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Table: book_clubs

CREATE TABLE IF NOT EXISTS book_clubs (
    book_club_id           SERIAL PRIMARY KEY,
    club_name              VARCHAR(150) NOT NULL UNIQUE,
    description            TEXT,
    focus_genre            VARCHAR(100),
    meeting_day            VARCHAR(20),
    meeting_time           TIME,
    meeting_frequency      VARCHAR(50),
    meeting_location       VARCHAR(150),
    max_members            INT CHECK (max_members >= 0),
    current_members_count  INT NOT NULL DEFAULT 0,
    created_by_user_id     INT REFERENCES users(user_id),
    club_status            VARCHAR(20) NOT NULL DEFAULT 'Active',
    rules                  TEXT,
    created_at             TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at             TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
