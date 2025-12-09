# playground.py
"""
Quick sanity test for SmartLibrary models.
Run with:
    python playground.py
from the project root.
"""

from datetime import date, timedelta

from backend.models.role import Role
from backend.models.user import User
from backend.models.book import Book
from backend.models.author import Author
from backend.models.member import Member
from backend.models.book_club import BookClub
from backend.models.loan import Loan


def main() -> None:
    # --- ROLE ---
    admin_role = Role(
        role_id=1,
        name="Admin",
        description="System administrator with full permissions.",
        can_manage_books=True,
        can_manage_members=True,
        can_manage_loans=True,
        can_manage_book_clubs=True,
        can_manage_users=True,
        can_run_reports=True,
    )

    # --- USER ---
    admin_user = User(
        user_id=1,
        username="admin_user",
        email="admin@example.com",
        password_hash="dummy_hash",  # just placeholder for now
        role=admin_role,
        is_active=True,
        phone_number="+23200000000",
    )

    # --- AUTHOR ---
    author = Author(
        author_id=1,
        first_name="Chinua",
        last_name="Achebe",
        nationality="Nigerian",
        gender="Male",
        date_of_birth="1930-11-16",
        email="chinua.achebe@example.com",
        short_bio="Pioneer of modern African literature.",
    )

    # --- MEMBER ---
    member = Member(
        member_id=1,
        student_id="LIMK12345",
        first_name="Ramadan",
        last_name="Stevens",
        email="ramadan.stevens@example.com",
        phone_number="+23211111111",
        faculty="ICT",
        department="Software Engineering",
        programme="BSc Software Engineering",
        level_of_study="Year 2",
        membership_status="Active",
        max_allowed_loans=3,
        address="Freetown, Sierra Leone",
    )

    # --- BOOK CLUB ---
    club = BookClub(
        book_club_id=1,
        club_name="African Classics Club",
        description="Focused on classic African novels and writers.",
        focus_genre="African Literature",
        meeting_day="Friday",
        meeting_time="17:00",
        meeting_frequency="Weekly",
        meeting_location="Library Reading Room",
        club_status="Active",
    )

    # --- BOOK ---
    book = Book(
        book_id=1,
        title="Things Fall Apart",
        publication_year=1958,
        total_copies=5,
        available_copies=3,
        shelf_location="FIC ACH",
        call_number="AFR FIC ACH",
        language="English",
        is_reference_only=False,
    )

    # --- LOAN ---
    loan_date = date.today()
    due_date = loan_date + timedelta(days=7)

    loan = Loan(
        loan_id=1,
        member=member,
        book=book,
        issued_by=admin_user,
        loan_date=loan_date,
        due_date=due_date,
        status="Borrowed",
        return_date=None,
        received_by=None,
        renewal_count=0,
        max_renewals_allowed=2,
        fine_amount=0.0,
        fine_paid_amount=0.0,
        fine_outstanding_amount=0.0,
        fine_status="None",
        notes="First test loan.",
    )

    # --- PRINT EVERYTHING ---
    print("=== ROLE ===")
    print(admin_role)
    print(admin_role.to_dict())
    print()

    print("=== USER ===")
    print(admin_user)
    print(admin_user.to_dict())
    print()

    print("=== AUTHOR ===")
    print(author)
    print(author.to_dict())
    print()

    print("=== MEMBER ===")
    print(member)
    print(member.to_dict())
    print()

    print("=== BOOK CLUB ===")
    print(club)
    print(club.to_dict())
    print()

    print("=== BOOK ===")
    print(book)
    print(book.to_dict())
    print("Book available?", book.is_available())
    print()

    print("=== LOAN ===")
    print(loan)
    print(loan.to_dict())
    print("Is loan overdue?", loan.is_overdue())
    print()


if __name__ == "__main__":
    main()
