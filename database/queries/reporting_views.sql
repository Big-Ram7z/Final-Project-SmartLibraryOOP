
-- REPORTING VIEWS
-- Logical "saved queries" for recurring reports


-- 1. View: all active (currently borrowed) loans
CREATE OR REPLACE VIEW active_loans_view AS
SELECT 
    l.loan_id,
    l.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    l.book_id,
    b.title,
    l.loan_date,
    l.due_date,
    l.status
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE l.status = 'Borrowed';


-- 2. View: overdue loans with fines
CREATE OR REPLACE VIEW overdue_loans_view AS
SELECT 
    l.loan_id,
    l.member_id,
    m.first_name || ' ' || m.last_name AS member_name,
    l.book_id,
    b.title,
    l.loan_date,
    l.due_date,
    CURRENT_DATE - l.due_date AS days_overdue,
    l.fine_amount,
    l.fine_outstanding_amount,
    l.fine_status
FROM loans l
JOIN members m ON l.member_id = m.member_id
JOIN books b ON l.book_id = b.book_id
WHERE l.status = 'Overdue';


-- 3. View: member borrowing summary (count + fines)
CREATE OR REPLACE VIEW member_borrowing_summary_view AS
SELECT 
    m.member_id,
    m.student_id,
    m.first_name,
    m.last_name,
    COUNT(l.loan_id) AS total_loans,
    SUM(l.fine_amount) AS total_fines_charged,
    SUM(l.fine_paid_amount) AS total_fines_paid,
    SUM(l.fine_outstanding_amount) AS total_fines_outstanding
FROM members m
LEFT JOIN loans l ON m.member_id = l.member_id
GROUP BY m.member_id
ORDER BY total_loans DESC;


-- 4. View: book popularity (how many times each book has been borrowed)
CREATE OR REPLACE VIEW book_popularity_view AS
SELECT 
    b.book_id,
    b.title,
    COUNT(l.loan_id) AS times_borrowed
FROM books b
LEFT JOIN loans l ON b.book_id = l.book_id
GROUP BY b.book_id
ORDER BY times_borrowed DESC;


-- 5. View: book club membership summary
CREATE OR REPLACE VIEW book_club_membership_view AS
SELECT 
    bc.book_club_id,
    bc.club_name,
    COUNT(bcm.member_id) AS total_members
FROM book_clubs bc
LEFT JOIN book_club_members bcm ON bc.book_club_id = bcm.book_club_id
GROUP BY bc.book_club_id
ORDER BY total_members DESC;
