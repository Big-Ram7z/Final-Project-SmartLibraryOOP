
-- TESTING QUERIES
-- Sanity checks and validation queries


-- 1. Count rows in each main table
SELECT 'roles' AS table_name, COUNT(*) AS row_count FROM roles
UNION ALL
SELECT 'users', COUNT(*) FROM users
UNION ALL
SELECT 'authors', COUNT(*) FROM authors
UNION ALL
SELECT 'members', COUNT(*) FROM members
UNION ALL
SELECT 'book_clubs', COUNT(*) FROM book_clubs
UNION ALL
SELECT 'books', COUNT(*) FROM books
UNION ALL
SELECT 'book_authors', COUNT(*) FROM book_authors
UNION ALL
SELECT 'book_club_members', COUNT(*) FROM book_club_members
UNION ALL
SELECT 'loans', COUNT(*) FROM loans;


-- 2. Check for any books where available_copies exceeds total_copies
SELECT 
    book_id,
    title,
    total_copies,
    available_copies
FROM books
WHERE available_copies > total_copies;


-- 3. Check for members who have more active loans than their max_allowed_loans
--    (requires that your status values are used consistently)
SELECT 
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    m.max_allowed_loans,
    COUNT(l.loan_id) AS active_loans
FROM members m
JOIN loans l ON m.member_id = l.member_id
WHERE l.status = 'Borrowed'
GROUP BY m.member_id
HAVING COUNT(l.loan_id) > m.max_allowed_loans;


-- 4. Check for loans whose status is 'Borrowed' but have a return_date set
SELECT 
    l.loan_id,
    m.first_name || ' ' || m.last_name AS member_name,
    b.title,
    l.status,
    l.loan_date,
    l.due_date,
    l.return_date
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE l.status = 'Borrowed'
  AND l.return_date IS NOT NULL;


-- 5. Check for overdue loans where status is not set to 'Overdue'
SELECT 
    l.loan_id,
    m.first_name || ' ' || m.last_name AS member_name,
    b.title,
    l.loan_date,
    l.due_date,
    l.status,
    CURRENT_DATE AS today
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE l.return_date IS NULL
  AND l.due_date < CURRENT_DATE
  AND l.status <> 'Overdue';


-- 6. Check for duplicate book_authors combinations
SELECT 
    book_id,
    author_id,
    COUNT(*) AS occurrences
FROM book_authors
GROUP BY book_id, author_id
HAVING COUNT(*) > 1;


-- 7. Check members who are in more than 3 book clubs (just a fun constraint test)
SELECT 
    m.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    COUNT(bcm.book_club_id) AS clubs_joined
FROM members m
JOIN book_club_members bcm ON m.member_id = bcm.member_id
GROUP BY m.member_id
HAVING COUNT(bcm.book_club_id) > 3;


-- 8. Test view: list all from active_loans_view
SELECT * FROM active_loans_view;


-- 9. Test view: list all from overdue_loans_view
SELECT * FROM overdue_loans_view;


-- 10. Test view: member borrowing summary
SELECT * FROM member_borrowing_summary_view
ORDER BY total_loans DESC;
