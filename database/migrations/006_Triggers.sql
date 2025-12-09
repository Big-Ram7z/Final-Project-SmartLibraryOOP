
-- 006 - TRIGGERS
-- 1) Prevent borrowing when limit reached
-- 2) Update book availability



-- 1. Trigger function: before inserting a loan
--    - Set due_date automatically if NULL
--    - Check member loan limit
--    - Check book availability
CREATE OR REPLACE FUNCTION trg_before_insert_loan()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_can_borrow     BOOLEAN;
    v_available_copies INT;
BEGIN
    -- If no loan_date provided, use today
    IF NEW.loan_date IS NULL THEN
        NEW.loan_date := CURRENT_DATE;
    END IF;

    -- If no due_date provided, calculate it (7-day default)
    IF NEW.due_date IS NULL THEN
        NEW.due_date := calculate_due_date(NEW.loan_date, 7);
    END IF;

    -- Ensure status has a default if not set
    IF NEW.status IS NULL THEN
        NEW.status := 'Borrowed';
    END IF;

    -- 1) Check member loan limit
    v_can_borrow := check_loan_limit(NEW.member_id);

    IF v_can_borrow = FALSE THEN
        RAISE EXCEPTION
            'Member % has reached their maximum loan limit.',
            NEW.member_id;
    END IF;

    -- 2) Check book availability
    SELECT available_copies
    INTO v_available_copies
    FROM books
    WHERE book_id = NEW.book_id;

    IF v_available_copies IS NULL THEN
        RAISE EXCEPTION
            'Book with ID % does not exist.', NEW.book_id;
    END IF;

    IF v_available_copies < 1 THEN
        RAISE EXCEPTION
            'No available copies left for book ID %.', NEW.book_id;
    END IF;

    RETURN NEW;
END;
$$;


-- Create the BEFORE INSERT trigger on loans
DROP TRIGGER IF EXISTS before_insert_loan ON loans;

CREATE TRIGGER before_insert_loan
BEFORE INSERT ON loans
FOR EACH ROW
EXECUTE FUNCTION trg_before_insert_loan();



-- 2. Trigger function: AFTER INSERT or UPDATE on loans
--    - Decrease available_copies when a book is borrowed
--    - Increase available_copies when a book is returned
--    Simple rule:
--      On INSERT:
--          if status = 'Borrowed' => available_copies = available_copies - 1
--      On UPDATE:
--          if moving from Borrowed/Overdue -> Returned => +1
CREATE OR REPLACE FUNCTION trg_after_loan_change()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_total_copies INT;
BEGIN
    -- Handle INSERT
    IF TG_OP = 'INSERT' THEN
        IF NEW.status = 'Borrowed' THEN
            UPDATE books
            SET available_copies = available_copies - 1
            WHERE book_id = NEW.book_id;
        END IF;

        RETURN NEW;
    END IF;

    -- Handle UPDATE
    IF TG_OP = 'UPDATE' THEN
        -- Case 1: Loan was Borrowed/Overdue and is now Returned
        IF (OLD.status IN ('Borrowed', 'Overdue'))
           AND NEW.status = 'Returned'
           AND NEW.return_date IS NOT NULL THEN

            UPDATE books
            SET available_copies = available_copies + 1
            WHERE book_id = NEW.book_id;

        END IF;

        -- OPTIONAL: if you want to guard against available_copies > total_copies
        -- you can enforce it here:
        SELECT total_copies
        INTO v_total_copies
        FROM books
        WHERE book_id = NEW.book_id;

        UPDATE books
        SET available_copies = LEAST(available_copies, v_total_copies)
        WHERE book_id = NEW.book_id;

        RETURN NEW;
    END IF;

    RETURN NEW;
END;
$$;


-- Create the AFTER INSERT OR UPDATE trigger on loans
DROP TRIGGER IF EXISTS after_loan_change ON loans;

CREATE TRIGGER after_loan_change
AFTER INSERT OR UPDATE ON loans
FOR EACH ROW
EXECUTE FUNCTION trg_after_loan_change();
