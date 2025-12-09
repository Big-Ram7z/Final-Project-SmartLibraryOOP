
-- 002 - INSERT SAMPLE DATA




-- 1. ROLES (10 records)

INSERT INTO roles (
    role_name, description,
    can_manage_books, can_manage_members,
    can_manage_loans, can_manage_book_clubs,
    can_manage_users, can_run_reports, is_system_role
)
VALUES
('Admin', 'System administrator with full permissions',
 TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE),

('Senior Librarian', 'Oversees all library operations',
 TRUE, TRUE, TRUE, TRUE, FALSE, TRUE, FALSE),

('Librarian', 'Handles day-to-day circulation tasks',
 TRUE, TRUE, TRUE, TRUE, FALSE, TRUE, FALSE),

('Assistant Librarian', 'Supports the librarians at the desk',
 TRUE, FALSE, TRUE, TRUE, FALSE, FALSE, FALSE),

('Library Manager', 'Manages staff and strategic planning',
 TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, FALSE),

('Student Assistant', 'Student helper with limited permissions',
 FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALSE),

('IT Support', 'Manages systems and technical issues',
 FALSE, FALSE, FALSE, FALSE, TRUE, FALSE, FALSE),

('Book Club Coordinator', 'Organises and runs book clubs',
 FALSE, FALSE, FALSE, TRUE, FALSE, FALSE, FALSE),

('Guest', 'Temporary login with minimal access',
 FALSE, FALSE, FALSE, FALSE, FALSE, FALSE, FALSE),

('Auditor', 'Can view reports but cannot modify data',
 FALSE, FALSE, FALSE, FALSE, FALSE, TRUE, FALSE);



-- ==========================================
-- 2. USERS (10 records, using roles above)
-- password_hash values are placeholders
-- ==========================================
INSERT INTO users (
    role_id, username, password_hash,
    email, phone_number, status
)
VALUES
(1, 'admin',      'hashed_admin_pw',     'admin@smartlibrary.com',          '+23270000001', 'Active'),
(3, 'librarian1', 'hashed_lib1_pw',      'librarian1@smartlibrary.com',     '+23270000002', 'Active'),
(3, 'librarian2', 'hashed_lib2_pw',      'librarian2@smartlibrary.com',     '+23270000003', 'Active'),
(4, 'assistant1', 'hashed_assistant1_pw','assistant1@smartlibrary.com',     '+23270000004', 'Active'),
(6, 'stud_asst1', 'hashed_student_pw1',  'stud_asst1@smartlibrary.com',     '+23270000005', 'Active'),
(8, 'club_coord', 'hashed_clubcoord_pw', 'clubcoord@smartlibrary.com',      '+23270000006', 'Active'),
(7, 'it_support', 'hashed_it_pw',        'itsupport@smartlibrary.com',      '+23270000007', 'Active'),
(2, 'senior_lib', 'hashed_seniorlib_pw', 'seniorlib@smartlibrary.com',      '+23270000008', 'Active'),
(9, 'guest_user', 'hashed_guest_pw',     'guest@smartlibrary.com',          '+23270000009', 'Inactive'),
(10,'auditor1',   'hashed_auditor_pw',   'auditor1@smartlibrary.com',       '+23270000010', 'Active');



-- ==========================================
-- 3. AUTHORS (10 records, African focus)
-- ==========================================
INSERT INTO authors (
    first_name, last_name, nationality, gender, short_bio
)
VALUES
('Chinua',      'Achebe',        'Nigerian',       'Male',   'Pioneer of modern African literature.'),
('Ngugi wa',    'Thiong''o',     'Kenyan',         'Male',   'East African novelist and academic.'),
('Mariama',     'Ba',            'Senegalese',     'Female', 'Known for her novel "So Long a Letter".'),
('Aminatta',    'Forna',         'Sierra Leonean', 'Female', 'Writer of memoirs and fiction on Sierra Leone.'),
('Syl',         'Cheney-Coker',  'Sierra Leonean', 'Male',   'Poet and novelist from Sierra Leone.'),
('Wole',        'Soyinka',       'Nigerian',       'Male',   'Nobel Prize-winning playwright and poet.'),
('Buchi',       'Emecheta',      'Nigerian',       'Female', 'Novelist focusing on women and diaspora.'),
('Tsitsi',      'Dangarembga',   'Zimbabwean',     'Female', 'Writer and filmmaker, author of "Nervous Conditions".'),
('Ngugi',       'wa Mirii',      'Kenyan',         'Male',   'Playwright and collaborator with Ngugi wa Thiong''o.'),
('NoViolet',    'Bulawayo',      'Zimbabwean',     'Female', 'Author of "We Need New Names".');




-- 4. MEMBERS (10 records, Sierra Leonean students)

INSERT INTO members (
    student_id, first_name, last_name, email, phone_number,
    faculty, department, programme, level_of_study,
    membership_start_date, membership_status, max_allowed_loans
)
VALUES
('ICT001', 'Ramadan',   'Stevens',  'ramadan.stevens@luct.edu',   '+23276000001',
 'Faculty of ICT', 'Software Engineering', 'BSc Software Engineering', 'Year 2',
 CURRENT_DATE - INTERVAL '200 days', 'Active', 3),

('ICT002', 'Aminata',   'Kamara',   'aminata.kamara@luct.edu',    '+23276000002',
 'Faculty of ICT', 'Multimedia', 'BSc Multimedia', 'Year 1',
 CURRENT_DATE - INTERVAL '150 days', 'Active', 3),

('ICT003', 'Joseph',    'Koroma',   'joseph.koroma@luct.edu',     '+23276000003',
 'Faculty of ICT', 'Network Engineering', 'BSc Network Engineering', 'Year 3',
 CURRENT_DATE - INTERVAL '300 days', 'Active', 4),

('BUS001', 'Mohamed',   'Conteh',   'mohamed.conteh@luct.edu',    '+23276000004',
 'Faculty of Business', 'Business Administration', 'BBA Business', 'Year 3',
 CURRENT_DATE - INTERVAL '365 days', 'Active', 4),

('BUS002', 'Isatu',     'Bangura',  'isatu.bangura@luct.edu',     '+23276000005',
 'Faculty of Business', 'Banking & Finance', 'BSc Banking & Finance', 'Year 2',
 CURRENT_DATE - INTERVAL '250 days', 'Active', 3),

('HUM001', 'Abdul',     'Sesay',    'abdul.sesay@luct.edu',       '+23276000006',
 'Faculty of Humanities', 'Mass Communication', 'BA Mass Communication', 'Year 1',
 CURRENT_DATE - INTERVAL '120 days', 'Active', 2),

('HUM002', 'Fatmata',   'Jalloh',   'fatmata.jalloh@luct.edu',    '+23276000007',
 'Faculty of Humanities', 'Journalism', 'BA Journalism', 'Year 4',
 CURRENT_DATE - INTERVAL '500 days', 'Active', 4),

('SCI001', 'Ibrahim',   'Kargbo',   'ibrahim.kargbo@luct.edu',    '+23276000008',
 'Faculty of Science', 'Environmental Science', 'BSc Env Science', 'Year 2',
 CURRENT_DATE - INTERVAL '220 days', 'Active', 3),

('SCI002', 'Zainab',    'Turay',    'zainab.turay@luct.edu',      '+23276000009',
 'Faculty of Science', 'Biology', 'BSc Biology', 'Year 1',
 CURRENT_DATE - INTERVAL '100 days', 'Active', 3),

('ICT004', 'Musa',      'Kabba',    'musa.kabba@luct.edu',        '+23276000010',
 'Faculty of ICT', 'Software Engineering', 'BSc Software Engineering', 'Year 1',
 CURRENT_DATE - INTERVAL '90 days', 'Active', 3);




-- 5. BOOK CLUBS (10 records)

INSERT INTO book_clubs (
    club_name, description, focus_genre,
    meeting_day, meeting_time, meeting_frequency,
    meeting_location, club_status
)
VALUES
('African Classics Club',
 'Discusses classic African novels and writers.',
 'African Literature',
 'Friday', TIME '16:00', 'Weekly',
 'Library Seminar Room 1', 'Active'),

('Tech & Innovation Reads',
 'Books on technology, programming and innovation.',
 'Technology / Non-fiction',
 'Wednesday', TIME '15:00', 'Fortnightly',
 'Library IT Lab', 'Active'),

('Women''s Voices Circle',
 'Focus on books written by African women.',
 'Feminist / Women''s Literature',
 'Tuesday', TIME '14:00', 'Weekly',
 'Reading Corner 2', 'Active'),

('First-Year Readers',
 'Helps first-year students build reading habits.',
 'Mixed',
 'Thursday', TIME '13:00', 'Weekly',
 'Library Group Study Room', 'Active'),

('Sci & Env Book Hub',
 'Science and environmental issues.',
 'Science / Environment',
 'Monday', TIME '16:30', 'Monthly',
 'Science Faculty Lounge', 'Active'),

('Business & Leadership',
 'Books on business, leadership and entrepreneurship.',
 'Business / Leadership',
 'Friday', TIME '11:00', 'Fortnightly',
 'Business Faculty Seminar Room', 'Active'),

('Poetry Evenings',
 'African and diaspora poetry readings.',
 'Poetry',
 'Saturday', TIME '17:00', 'Monthly',
 'Library Courtyard', 'Active'),

('Digital Skills Club',
 'Guides to digital literacy, coding, and careers.',
 'Technology / Careers',
 'Tuesday', TIME '10:00', 'Weekly',
 'ICT Lab 2', 'Active'),

('History & Memoir Circle',
 'Historical texts and personal memoirs.',
 'History / Memoir',
 'Thursday', TIME '17:00', 'Monthly',
 'History Department Seminar Room', 'Active'),

('Faith & Philosophy Reads',
 'Texts on ethics, faith and philosophy.',
 'Religion / Philosophy',
 'Sunday', TIME '15:00', 'Monthly',
 'Multi-faith Centre', 'Active');




-- 6. BOOKS (10 records, mix of African & technical)

INSERT INTO books (
    title, subtitle, edition, publication_year,
    language, summary,
    total_copies, available_copies,
    shelf_location, call_number,
    format, page_count, is_reference_only, is_archived
)
VALUES
('Things Fall Apart', NULL, '1st', 1958,
 'English',
 'A novel about pre-colonial Igbo society and the impact of colonialism.',
 5, 3,
 'A1-01', '823.3 ACH', 'Paperback', 209, FALSE, FALSE),

('A Grain of Wheat', NULL, '2nd', 1967,
 'English',
 'A story set in Kenya during the Mau Mau struggle for independence.',
 4, 2,
 'A1-02', '823.3 NGU', 'Paperback', 248, FALSE, FALSE),

('So Long a Letter', NULL, '1st', 1979,
 'English',
 'An epistolary novel exploring the lives of women in Senegal.',
 6, 5,
 'A1-03', '843.9 MAR', 'Paperback', 96, FALSE, FALSE),

('The Devil that Danced on the Water', NULL, '1st', 2002,
 'English',
 'A memoir about Sierra Leone''s history and personal memory.',
 3, 3,
 'A1-04', '920.06 FOR', 'Paperback', 320, FALSE, FALSE),

('The Last Harmattan of Alusine Dunbar', NULL, '1st', 1990,
 'English',
 'A novel blending history and politics in a fictional West African state.',
 2, 1,
 'A1-05', '823.3 CHE', 'Paperback', 256, FALSE, FALSE),

('Nervous Conditions', NULL, '1st', 1988,
 'English',
 'A coming-of-age story set in Zimbabwe.',
 4, 3,
 'A1-06', '823.9 TSA', 'Paperback', 208, FALSE, FALSE),

('Intro to Programming with Python', 'A practical guide for beginners', '2nd', 2019,
 'English',
 'An introductory textbook for Python programming.',
 5, 4,
 'B2-01', '005.13 INT', 'Paperback', 450, FALSE, FALSE),

('Database System Concepts', NULL, '6th', 2010,
 'English',
 'Foundational textbook on database systems and SQL.',
 3, 1,
 'B2-02', '005.7 DAT', 'Hardcover', 1200, FALSE, FALSE),

('Clean Code', 'A Handbook of Agile Software Craftsmanship', '1st', 2008,
 'English',
 'Guidelines for writing clean, maintainable code.',
 3, 3,
 'B2-03', '005.1 CLE', 'Paperback', 464, FALSE, FALSE),

('African Poetry Anthology', NULL, '1st', 2015,
 'English',
 'A collection of contemporary African poems.',
 4, 4,
 'C1-01', '808.1 AFR', 'Paperback', 300, FALSE, FALSE);



-- 7. BOOK_AUTHORS (link table, many-to-many)
-- Assume:
-- authors 1..10 as inserted above
-- books   1..10 as inserted above

INSERT INTO book_authors (book_id, author_id, is_primary_author, contribution_type)
VALUES
(1, 1, TRUE,  'Author'),   -- Things Fall Apart - Achebe
(2, 2, TRUE,  'Author'),   -- A Grain of Wheat - Ngugi wa Thiong'o
(3, 3, TRUE,  'Author'),   -- So Long a Letter - Mariama Ba
(4, 4, TRUE,  'Author'),   -- The Devil that Danced on the Water - Aminatta Forna
(5, 5, TRUE,  'Author'),   -- Last Harmattan of Alusine Dunbar - Cheney-Coker
(6, 8, TRUE,  'Author'),   -- Nervous Conditions - Tsitsi Dangarembga
(7, 4, FALSE, 'Contributor'), -- Intro to Programming with Python - we pretend Forna wrote preface
(7, 7, TRUE,  'Author'),   -- Intro to Programming with Python - Emecheta (fictional tech role)
(8, 6, TRUE,  'Author'),   -- Database System Concepts - Soyinka (fictional academic edit)
(9, 6, FALSE, 'Contributor'),
(9, 7, TRUE,  'Author'),
(10,5, TRUE,  'Editor'),
(10,1,FALSE,  'Contributor'),
(10,2,FALSE,  'Contributor'),
(2,9, FALSE,  'Co-author');




-- 8. BOOK_CLUB_MEMBERS (20+ membership links)
-- book_clubs: 1..10
-- members   : 1..10

INSERT INTO book_club_members (
    book_club_id, member_id, joined_at,
    is_club_admin, membership_status
)
VALUES
(1, 1, CURRENT_DATE - INTERVAL '100 days', TRUE,  'Active'),
(1, 2, CURRENT_DATE - INTERVAL '90 days',  FALSE, 'Active'),
(1, 4, CURRENT_DATE - INTERVAL '80 days',  FALSE, 'Active'),
(2, 1, CURRENT_DATE - INTERVAL '70 days',  FALSE, 'Active'),
(2, 3, CURRENT_DATE - INTERVAL '60 days',  TRUE,  'Active'),
(2, 7, CURRENT_DATE - INTERVAL '50 days',  FALSE, 'Active'),
(3, 2, CURRENT_DATE - INTERVAL '40 days',  TRUE,  'Active'),
(3, 5, CURRENT_DATE - INTERVAL '35 days',  FALSE, 'Active'),
(3, 9, CURRENT_DATE - INTERVAL '30 days',  FALSE, 'Active'),
(4, 6, CURRENT_DATE - INTERVAL '25 days',  TRUE,  'Active'),
(4, 10,CURRENT_DATE - INTERVAL '20 days',  FALSE, 'Active'),
(5, 8, CURRENT_DATE - INTERVAL '18 days',  TRUE,  'Active'),
(5, 3, CURRENT_DATE - INTERVAL '15 days',  FALSE, 'Active'),
(6, 4, CURRENT_DATE - INTERVAL '14 days',  TRUE,  'Active'),
(6, 5, CURRENT_DATE - INTERVAL '13 days',  FALSE, 'Active'),
(7, 7, CURRENT_DATE - INTERVAL '12 days',  TRUE,  'Active'),
(7, 1, CURRENT_DATE - INTERVAL '11 days',  FALSE, 'Active'),
(8, 2, CURRENT_DATE - INTERVAL '10 days',  TRUE,  'Active'),
(8, 9, CURRENT_DATE - INTERVAL '9 days',   FALSE, 'Active'),
(9, 6, CURRENT_DATE - INTERVAL '8 days',   TRUE,  'Active'),
(9, 8, CURRENT_DATE - INTERVAL '7 days',   FALSE, 'Active'),
(10,10,CURRENT_DATE - INTERVAL '6 days',   TRUE,  'Active'),
(10,3, CURRENT_DATE - INTERVAL '5 days',   FALSE, 'Active');




-- 9. LOANS (10 records)
-- users: 1=admin, 2=librarian1, 3=librarian2, 4=assistant1, ...
-- members: 1..10
-- books:   1..10
-- mixture of Borrowed, Returned, Overdue

INSERT INTO loans (
    member_id, book_id, issued_by_user_id,
    received_by_user_id,
    loan_date, due_date, return_date,
    status, renewal_count, max_renewals_allowed,
    fine_amount, fine_paid_amount, fine_outstanding_amount, fine_status
)
VALUES
-- 1: Active loan (Ramadan, DB book)
(1, 8, 2,
 NULL,
 CURRENT_DATE - INTERVAL '3 days',
 CURRENT_DATE + INTERVAL '4 days',
 NULL,
 'Borrowed', 0, 2,
 0, 0, 0, 'None'),

-- 2: Returned on time
(2, 1, 2,
 2,
 CURRENT_DATE - INTERVAL '20 days',
 CURRENT_DATE - INTERVAL '13 days',
 CURRENT_DATE - INTERVAL '14 days',
 'Returned', 0, 2,
 0, 0, 0, 'None'),

-- 3: Overdue, fine pending
(3, 2, 3,
 NULL,
 CURRENT_DATE - INTERVAL '18 days',
 CURRENT_DATE - INTERVAL '11 days',
 NULL,
 'Overdue', 0, 2,
 15000, 0, 15000, 'Pending'),

-- 4: Returned late, fine paid
(4, 3, 2,
 2,
 CURRENT_DATE - INTERVAL '30 days',
 CURRENT_DATE - INTERVAL '23 days',
 CURRENT_DATE - INTERVAL '20 days',
 'Returned', 1, 2,
 10000, 10000, 0, 'Paid'),

-- 5: Active Python textbook loan
(5, 7, 3,
 NULL,
 CURRENT_DATE - INTERVAL '2 days',
 CURRENT_DATE + INTERVAL '5 days',
 NULL,
 'Borrowed', 0, 2,
 0, 0, 0, 'None'),

-- 6: Old completed loan, no fine
(6, 6, 2,
 3,
 CURRENT_DATE - INTERVAL '60 days',
 CURRENT_DATE - INTERVAL '53 days',
 CURRENT_DATE - INTERVAL '52 days',
 'Returned', 0, 2,
 0, 0, 0, 'None'),

-- 7: Active Clean Code loan
(7, 9, 2,
 NULL,
 CURRENT_DATE - INTERVAL '5 days',
 CURRENT_DATE + INTERVAL '2 days',
 NULL,
 'Borrowed', 0, 2,
 0, 0, 0, 'None'),

-- 8: Overdue African Poetry Anthology
(8, 10, 3,
 NULL,
 CURRENT_DATE - INTERVAL '25 days',
 CURRENT_DATE - INTERVAL '18 days',
 NULL,
 'Overdue', 1, 2,
 20000, 0, 20000, 'Pending'),

-- 9: Returned DB book very late, fine partially paid
(9, 8, 2,
 3,
 CURRENT_DATE - INTERVAL '45 days',
 CURRENT_DATE - INTERVAL '38 days',
 CURRENT_DATE - INTERVAL '30 days',
 'Returned', 2, 2,
 30000, 15000, 15000, 'Partial'),

-- 10: Active Intro to Programming loan
(10,7, 4,
 NULL,
 CURRENT_DATE - INTERVAL '1 day',
 CURRENT_DATE + INTERVAL '6 days',
 NULL,
 'Borrowed', 0, 2,
 0, 0, 0, 'None');
