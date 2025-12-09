# tests/test_sanity.py
"""
Full sanity test for:
- DB connection
- BookDAO
- MemberDAO
- UserDAO
- LoanDAO

Run from project root with:
    python -m tests.test_sanity
"""

from database.connection import test_connection
from backend.dao.book_dao import BookDAO
from backend.dao.member_dao import MemberDAO
from backend.dao.user_dao import UserDAO
from backend.dao.loan_dao import LoanDAO


def main() -> None:
    print("=== 1) DATABASE CONNECTION ===")
    test_connection()  # will print version / errors itself
    print()

    book_dao = BookDAO()
    member_dao = MemberDAO()
    user_dao = UserDAO()
    loan_dao = LoanDAO()

    # --- BOOKS ---
    print("=== 2) BOOKS (books table) ===")
    books = book_dao.get_all_books()
    print(f"Total books found: {len(books)}")
    for book in books[:5]:  # show first 5
        print(" -", book)
    print()

    # --- MEMBERS ---
    print("=== 3) MEMBERS (members table) ===")
    members = member_dao.get_all_members()
    print(f"Total members found: {len(members)}")
    for member in members[:5]:
        print(" -", member)
    print()

    # --- USER LOOKUP (admin) ---
    print("=== 4) USER LOOKUP (users + roles tables) ===")
    username_to_test = "admin"  # this exists in your sample data
    user = user_dao.get_user_by_username(username_to_test)
    if user is None:
        print(f"User {username_to_test!r} not found!")
    else:
        print("User object:", user)
        print("User dict:", user.to_dict())
        print("Is active?:", user.is_active)
        print("Role:", user.role)
        print("Permissions:", {
            "can_manage_books": user.role.can_manage_books,
            "can_manage_members": user.role.can_manage_members,
            "can_manage_loans": user.role.can_manage_loans,
            "can_manage_book_clubs": user.role.can_manage_book_clubs,
            "can_manage_users": user.role.can_manage_users,
            "can_run_reports": user.role.can_run_reports,
        })
    print()

    # --- LOANS FOR A REAL MEMBER ---
    print("=== 5) LOANS FOR MEMBER 1 (Ramadan) ===")
    member_id_to_test = 1  # 'Ramadan Stevens' in your sample data
    loans = loan_dao.get_loans_by_member(member_id_to_test)
    print(f"Loans found for member_id={member_id_to_test}: {len(loans)}")
    for loan in loans:
        print(" -", loan)
        print("   -> Overdue?:", loan.is_overdue())
    print()

    print("=== SANITY TEST COMPLETE ===")


if __name__ == "__main__":
    main()
