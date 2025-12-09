# backend/services/loan_service.py

from __future__ import annotations
from typing import List, Tuple

import psycopg2

from database.connection import get_connection
from backend.dao.book_dao import BookDAO
from backend.dao.member_dao import MemberDAO
from backend.dao.loan_dao import LoanDAO
from backend.models.loan import Loan
from backend.models.book import Book
from backend.models.member import Member


class LoanService:
    """
    High-level loan / circulation service.

    Coordinates:
    - MemberDAO
    - BookDAO
    - LoanDAO
    - Database triggers & functions
    """

    def __init__(
        self,
        book_dao: BookDAO | None = None,
        member_dao: MemberDAO | None = None,
        loan_dao: LoanDAO | None = None,
    ) -> None:
        self._book_dao = book_dao or BookDAO()
        self._member_dao = member_dao or MemberDAO()
        self._loan_dao = loan_dao or LoanDAO()

    # ------------------------------
    # 1) BORROW / ISSUE A BOOK
    # ------------------------------

    def borrow_book(
        self,
        member_id: int,
        book_id: int,
        issued_by_user_id: int,
    ) -> Tuple[bool, str, int | None]:
        """
        Issues a book to a member.

        Relies on:
        - trg_before_insert_loan: checks loan limit + availability, sets dates
        - trg_after_loan_change: updates available_copies

        Returns (success_flag, message, loan_id_or_None).
        """

        # Step 1: validate member exists
        member: Member | None = self._member_dao.get_member_by_id(member_id)
        if member is None:
            return False, f"Member with ID {member_id} does not exist.", None

        # Step 2: validate book exists
        book: Book | None = self._book_dao.get_book_by_id(book_id)
        if book is None:
            return False, f"Book with ID {book_id} does not exist.", None

        # Step 3: attempt to create the loan using LoanDAO
        try:
            new_loan_id = self._loan_dao.create_loan(
                member_id=member_id,
                book_id=book_id,
                issued_by_user_id=issued_by_user_id,
            )
            return True, f"Loan created successfully with ID {new_loan_id}.", new_loan_id

        except psycopg2.Error as e:
            # This will catch errors raised by triggers, e.g.:
            #  - 'Member X has reached their maximum loan limit.'
            #  - 'No available copies left for book ID X.'
            return False, f"Database error while creating loan: {e.pgerror}", None
        except Exception as e:
            return False, f"Unexpected error while creating loan: {e}", None

    # ------------------------------
    # 2) MEMBER LOANS
    # ------------------------------

    def get_loans_for_member(self, member_id: int) -> List[Loan]:
        """
        Returns all loans (Borrowed / Returned / Overdue) for a given member.
        """
        return self._loan_dao.get_loans_by_member(member_id)

    # ------------------------------
    # 3) REPORTING VIA VIEWS
    # ------------------------------

    def get_active_loans_view(self) -> List[dict]:
        """
        Returns rows from active_loans_view as dictionaries.
        """
        sql = "SELECT * FROM active_loans_view ORDER BY due_date;"
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_overdue_loans_view(self) -> List[dict]:
        """
        Returns rows from overdue_loans_view as dictionaries.
        """
        sql = "SELECT * FROM overdue_loans_view ORDER BY days_overdue DESC;"
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()
        return [dict(row) for row in rows]

    def get_member_borrowing_summary_view(self) -> List[dict]:
        """
        Returns rows from member_borrowing_summary_view as dictionaries.
        """
        sql = """
            SELECT *
            FROM member_borrowing_summary_view
            ORDER BY total_loans DESC;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()
        return [dict(row) for row in rows]
