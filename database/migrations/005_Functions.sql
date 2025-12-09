
-- 005 - FUNCTIONS
-- 1) Calculate due dates
-- 2) Check loan limits




-- 1. Function: calculate_due_date
--    Given a loan_date and number of days, return the due date.
--    Default loan period = 7 days.
CREATE OR REPLACE FUNCTION calculate_due_date(
    p_loan_date DATE,
    p_loan_period_days INT DEFAULT 7
)
RETURNS DATE
LANGUAGE plpgsql
AS $$
BEGIN
    IF p_loan_date IS NULL THEN
        -- if no date provided, use today
        RETURN CURRENT_DATE + p_loan_period_days;
    END IF;

    RETURN p_loan_date + p_loan_period_days;
END;
$$;



-- 2. Function: get_active_loans_count
--    Returns how many ACTIVE loans a member currently has.
--    We treat 'Borrowed' and 'Overdue' as "active" (book still out).
CREATE OR REPLACE FUNCTION get_active_loans_count(
    p_member_id INT
)
RETURNS INT
LANGUAGE plpgsql
AS $$
DECLARE
    v_count INT;
BEGIN
    SELECT COUNT(*)
    INTO v_count
    FROM loans
    WHERE member_id = p_member_id
      AND status IN ('Borrowed', 'Overdue');

    RETURN COALESCE(v_count, 0);
END;
$$;



-- 3. Function: check_loan_limit
--    Checks whether a member is allowed to borrow another book.
--    Returns TRUE if they are below their max_allowed_loans,
--    FALSE if they have reached/exceeded the limit.
CREATE OR REPLACE FUNCTION check_loan_limit(
    p_member_id INT
)
RETURNS BOOLEAN
LANGUAGE plpgsql
AS $$
DECLARE
    v_max_allowed   INT;
    v_active_loans  INT;
BEGIN
    -- get max_allowed_loans for this member
    SELECT max_allowed_loans
    INTO v_max_allowed
    FROM members
    WHERE member_id = p_member_id;

    IF v_max_allowed IS NULL THEN
        -- if member not found or no limit set, treat as 0 (cannot borrow)
        RETURN FALSE;
    END IF;

    -- count active loans
    v_active_loans := get_active_loans_count(p_member_id);

    IF v_active_loans < v_max_allowed THEN
        RETURN TRUE;
    ELSE
        RETURN FALSE;
    END IF;
END;
$$;
