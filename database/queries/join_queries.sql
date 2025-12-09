
-- JOIN QUERIES
-- Multi-table SELECTs using JOINs


-- 1. List all books with their primary author (if marked)
SELECT 
    b.book_id,
    b.title,
    b.publication_year,
    a.first_name || ' ' || a.last_name AS author_name,
    ba.is_primary_author
FROM books b
JOIN book_authors ba ON b.book_id = ba.book_id
JOIN authors a ON ba.author_id = a.author_id
WHERE ba.is_primary_author = TRUE
ORDER BY b.title;


-- 2. Find books by a specific author name (surname example)
--    e.g. all books by 'Achebe'
SELECT 
    b.book_id,
    b.title,
    b.publication_year,
    a.first_name,
    a.last_name
FROM books b
JOIN book_authors ba ON b.book_id = ba.book_id
JOIN authors a ON ba.author_id = a.author_id
WHERE a.last_name = 'Achebe'
ORDER BY b.title;


-- 3. Find all authors of a given book (by book_id)
SELECT 
    b.book_id,
    b.title,
    a.author_id,
    a.first_name,
    a.last_name,
    ba.contribution_type,
    ba.is_primary_author
FROM books b
JOIN book_authors ba ON b.book_id = ba.book_id
JOIN authors a ON ba.author_id = a.author_id
WHERE b.book_id = 1;   -- change ID as needed


-- 4. List all currently borrowed books (status = 'Borrowed')
SELECT 
    l.loan_id,
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    b.book_id,
    b.title,
    l.loan_date,
    l.due_date,
    l.status
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE l.status = 'Borrowed'
ORDER BY l.due_date;


-- 5. List all books borrowed by a specific member
SELECT 
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    b.book_id,
    b.title,
    l.loan_date,
    l.due_date,
    l.return_date,
    l.status
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE m.member_id = 1          -- change member_id as needed
ORDER BY l.loan_date DESC;


-- 6. Find all overdue books (status = 'Overdue')
SELECT 
    l.loan_id,
    m.first_name || ' ' || m.last_name AS member_name,
    b.title,
    l.loan_date,
    l.due_date,
    CURRENT_DATE - l.due_date AS days_overdue,
    l.fine_amount,
    l.fine_outstanding_amount
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE l.status = 'Overdue'
ORDER BY days_overdue DESC;


-- 7. Count how many books each member has borrowed (lifetime)
SELECT 
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    COUNT(l.loan_id) AS total_loans
FROM members m
LEFT JOIN loans l ON m.member_id = l.member_id
GROUP BY m.member_id
ORDER BY total_loans DESC;


-- 8. List all members of a specific book club
SELECT 
    bc.book_club_id,
    bc.club_name,
    m.member_id,
    m.first_name,
    m.last_name,
    bcm.joined_at,
    bcm.is_club_admin
FROM book_clubs bc
JOIN book_club_members bcm ON bc.book_club_id = bcm.book_club_id
JOIN members m ON bcm.member_id = m.member_id
WHERE bc.book_club_id = 1     -- change club ID as needed
ORDER BY m.last_name, m.first_name;


-- 9. List all book clubs that a specific member belongs to
SELECT 
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    bc.book_club_id,
    bc.club_name,
    bcm.joined_at
FROM members m
JOIN book_club_members bcm ON m.member_id = bcm.member_id
JOIN book_clubs bc ON bc.book_club_id = bcm.book_club_id
WHERE m.member_id = 1         -- change member ID as needed
ORDER BY bc.club_name;


-- 10. Authentication: get user with role details by username
SELECT 
    u.user_id,
    u.username,
    u.email,
    r.role_name,
    r.can_manage_books,
    r.can_manage_members,
    r.can_manage_loans,
    r.can_manage_book_clubs,
    r.can_manage_users,
    r.can_run_reports
FROM users u
JOIN roles r ON u.role_id = r.role_id
WHERE u.username = 'admin';   -- change username as needed;
