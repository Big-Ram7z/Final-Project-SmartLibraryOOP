
-- BASIC QUERIES
-- Single-table SELECTs for core entities


-- 1. List all books
SELECT *
FROM books
ORDER BY title;


-- 2. List key details of all books
SELECT 
    book_id, 
    title, 
    publication_year, 
    shelf_location, 
    available_copies
FROM books
ORDER BY title;


-- 3. List all authors
SELECT 
    author_id,
    first_name,
    last_name,
    nationality,
    gender
FROM authors
ORDER BY last_name, first_name;


-- 4. List all members
SELECT 
    member_id,
    student_id,
    first_name,
    last_name,
    email,
    phone_number,
    membership_status
FROM members
ORDER BY last_name, first_name;


-- 5. Find a member by student ID
SELECT *
FROM members
WHERE student_id = 'ICT001';


-- 6. List only active members
SELECT 
    member_id,
    student_id,
    first_name,
    last_name,
    membership_status
FROM members
WHERE membership_status = 'Active'
ORDER BY last_name;


-- 7. List all book clubs
SELECT 
    book_club_id,
    club_name,
    focus_genre,
    meeting_day,
    meeting_time,
    meeting_frequency
FROM book_clubs
ORDER BY club_name;


-- 8. List books that currently have zero available copies
SELECT 
    book_id,
    title,
    total_copies,
    available_copies
FROM books
WHERE available_copies = 0;


-- 9. List all loans (raw)
SELECT *
FROM loans
ORDER BY loan_date DESC;


-- 10. List all roles (authentication / authorisation)
SELECT 
    role_id,
    role_name,
    description
FROM roles
ORDER BY role_id;
