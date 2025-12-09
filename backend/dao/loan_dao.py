# backend/dao/loan_dao.py

from __future__ import annotations
from typing import List, Dict

from database.connection import get_connection
from backend.models.loan import Loan
from backend.models.book import Book
from backend.models.member import Member
from backend.models.user import User
from backend.models.role import Role


class LoanDAO:
    """Data access object for Loan-related operations."""
    def mark_loan_returned(self, loan_id: int, received_by_user_id: int) -> None:
        """
        Mark a loan as returned *today*.

        - Sets status = 'Returned'
        - Sets return_date = CURRENT_DATE
        - Sets received_by_user_id
        - Lets your AFTER UPDATE trigger handle available_copies.
        """
        sql = """
            UPDATE loans
            SET
                status = 'Returned',
                return_date = CURRENT_DATE,
                received_by_user_id = %s,
                updated_at = NOW()
            WHERE loan_id = %s;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (received_by_user_id, loan_id))
            conn.commit()


    # --------------------------------------
    # 1) Create a new loan
    # --------------------------------------
    def create_loan(self, member_id: int, book_id: int, issued_by_user_id: int) -> int:
        """
        Creates a new loan row using your calculate_due_date(...) function
        in PostgreSQL and returns the new loan_id.
        """
        sql = """
            INSERT INTO loans (
                member_id,
                book_id,
                issued_by_user_id,
                loan_date,
                due_date
            )
            VALUES (
                %s,
                %s,
                %s,
                CURRENT_DATE,
                calculate_due_date(CURRENT_DATE)
            )
            RETURNING loan_id;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (member_id, book_id, issued_by_user_id))
                row = cur.fetchone()
            conn.commit()

        return row["loan_id"]

    # --------------------------------------
    # 2) Loans for a single member (full model objects)
    # --------------------------------------
    def get_loans_by_member(self, member_id: int) -> List[Loan]:
        """
        Returns a list of Loan model objects (with embedded Book, Member, User)
        for the given member_id.
        """
        sql = """
            SELECT
                l.loan_id,
                l.member_id,
                l.book_id,
                l.issued_by_user_id,
                l.loan_date,
                l.due_date,
                l.return_date,
                l.status,
                l.renewal_count,
                l.max_renewals_allowed,
                l.fine_amount,
                l.fine_paid_amount,
                l.fine_outstanding_amount,
                l.fine_status,
                l.notes,

                -- book
                b.title AS book_title,
                b.publication_year,
                b.total_copies,
                b.available_copies,
                b.shelf_location,
                b.call_number,
                b.language,
                b.is_reference_only,

                -- member
                m.first_name AS member_first_name,
                m.last_name AS member_last_name,
                m.student_id,
                m.email AS member_email,

                -- issued_by user
                u.username AS issued_by_username,
                u.email     AS issued_by_email
            FROM loans l
            JOIN books   b ON b.book_id   = l.book_id
            JOIN members m ON m.member_id = l.member_id
            JOIN users   u ON u.user_id   = l.issued_by_user_id
            WHERE l.member_id = %s
            ORDER BY l.loan_date DESC;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (member_id,))
                rows = cur.fetchall()

        loans: List[Loan] = []

        for row in rows:
            # --- Build Book model ---
            book = Book(
                book_id=row["book_id"],
                title=row["book_title"],
                publication_year=row["publication_year"],
                total_copies=row["total_copies"],
                available_copies=row["available_copies"],
                shelf_location=row["shelf_location"],
                call_number=row["call_number"],
                language=row["language"],
                is_reference_only=row["is_reference_only"],
            )

            # --- Build Member model (minimal fields for GUI) ---
            member = Member(
                member_id=row["member_id"],
                student_id=row["student_id"],
                first_name=row["member_first_name"],
                last_name=row["member_last_name"],
                email=row["member_email"],
                phone_number=None,
                faculty=None,
                department=None,
                programme=None,
                level_of_study=None,
                membership_status="Active",
                max_allowed_loans=3,
                address=None,
            )

            # --- Minimal Role + User for "issued_by" ---
            issued_by_role = Role(
                role_id=None,
                name="SystemUser",
                description="Placeholder role for loan listing.",
            )

            issued_by_user = User(
                user_id=row["issued_by_user_id"],
                username=row["issued_by_username"],
                email=row["issued_by_email"],
                password_hash="",
                role=issued_by_role,
                is_active=True,
            )

            # --- Build Loan model ---
            loan = Loan(
                loan_id=row["loan_id"],
                member=member,
                book=book,
                issued_by=issued_by_user,
                received_by=None,
                loan_date=row["loan_date"],
                due_date=row["due_date"],
                return_date=row["return_date"],
                status=row["status"],
                renewal_count=row["renewal_count"],
                max_renewals_allowed=row["max_renewals_allowed"],
                fine_amount=row["fine_amount"],
                fine_paid_amount=row["fine_paid_amount"],
                fine_outstanding_amount=row["fine_outstanding_amount"],
                fine_status=row["fine_status"],
                notes=row["notes"],
            )

            loans.append(loan)

        return loans

    # --------------------------------------
    # 3) Active loans (for Active Loans tab)
    # --------------------------------------
    def get_active_loans(self) -> List[Dict]:
        """
        Returns raw rows from active_loans_view.
        Expected columns (from your SQL view):
          loan_id, member_id, member_name, book_id, title,
          loan_date, due_date, status
        """
        sql = """
            SELECT
                loan_id,
                member_id,
                member_name,
                book_id,
                title,
                loan_date,
                due_date,
                status
            FROM active_loans_view
            ORDER BY due_date;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()

        return rows

    # --------------------------------------
    # 4) Overdue loans (for Overdue Loans tab)
    # --------------------------------------
    def get_overdue_loans(self) -> List[Dict]:
        """
        Returns rows from overdue_loans_view.

        Expected columns (from your SQL view):
          loan_id, member_id, member_name,
          book_id, title,
          loan_date, due_date,
          days_overdue,
          fine_amount, fine_outstanding_amount, fine_status
        """
        sql = """
            SELECT
                loan_id,
                member_id,
                member_name,
                book_id,
                title,
                loan_date,
                due_date,
                days_overdue,
                fine_amount,
                fine_outstanding_amount,
                fine_status
            FROM overdue_loans_view
            ORDER BY days_overdue DESC;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()

        return rows
    
