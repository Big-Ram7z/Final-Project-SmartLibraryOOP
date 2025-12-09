# tests/test_services.py
"""
Service layer sanity test:

- AuthService.login()
- LoanService.borrow_book()
- LoanService reporting methods

Run from project root with:
    python -m tests.test_services
"""

from backend.services.auth_service import AuthService
from backend.services.loan_service import LoanService


def main() -> None:
    auth_service = AuthService()
    loan_service = LoanService()

    # 1) AUTH: LOGIN AS ADMIN
    print("=== 1) AUTH: LOGIN AS 'admin' ===")
    # Remember: for this project, password_hash is used as password.
    username = "admin"
    password = "hashed_admin_pw"  # matches sample data in SQL
    success, user, message = auth_service.login(username, password)
    print("Login message:", message)
    print("Success?:", success)
    if user:
        print("Logged-in user:", user)
        print("Role:", user.role)
        print("Can manage loans?:", auth_service.user_can_manage_loans(user))
    print()

    # 2) LOANS: BORROW A BOOK FOR MEMBER 1
    print("=== 2) LOANS: BORROW BOOK_ID=1 FOR MEMBER_ID=1 ISSUED_BY admin (user_id=1 or 2) ===")
    member_id = 1      # Ramadan
    book_id = 1        # 'Things Fall Apart'
    issued_by_user_id = 2  # 'librarian1' (from your SQL sample)

    success, message, loan_id = loan_service.borrow_book(
        member_id=member_id,
        book_id=book_id,
        issued_by_user_id=issued_by_user_id,
    )
    print("Borrow result:", message)
    print("Success?:", success)
    print("New loan_id:", loan_id)
    print()

    # 3) LOANS: SHOW LOANS FOR MEMBER 1
    print("=== 3) LOANS: ALL LOANS FOR MEMBER 1 ===")
    loans = loan_service.get_loans_for_member(member_id)
    print(f"Total loans for member {member_id}: {len(loans)}")
    for loan in loans:
        print(" -", loan, "| Overdue?:", loan.is_overdue())
    print()

    # 4) REPORTS: ACTIVE LOANS VIEW
    print("=== 4) REPORTS: ACTIVE LOANS VIEW ===")
    active_loans = loan_service.get_active_loans_view()
    for row in active_loans:
        print(
            f"  loan_id={row['loan_id']}, member={row['member_name']}, "
            f"book={row['title']}, status=Borrowed, due_date={row['due_date']}"
        )
    print()

    # 5) REPORTS: OVERDUE LOANS VIEW
    print("=== 5) REPORTS: OVERDUE LOANS VIEW ===")
    overdue_loans = loan_service.get_overdue_loans_view()
    for row in overdue_loans:
        print(
            f"  loan_id={row['loan_id']}, member={row['member_name']}, "
            f"book={row['title']}, days_overdue={row['days_overdue']}, "
            f"fine_outstanding={row['fine_outstanding_amount']}"
        )
    print()

    # 6) REPORTS: MEMBER BORROWING SUMMARY
    print("=== 6) REPORTS: MEMBER BORROWING SUMMARY VIEW ===")
    summary_rows = loan_service.get_member_borrowing_summary_view()
    for row in summary_rows:
        print(
            f"  member_id={row['member_id']}, "
            f"name={row['first_name']} {row['last_name']}, "
            f"total_loans={row['total_loans']}, "
            f"fines_outstanding={row['total_fines_outstanding']}"
        )


if __name__ == "__main__":
    main()
