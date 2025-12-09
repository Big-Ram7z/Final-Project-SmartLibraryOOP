# backend/models/loan.py

from __future__ import annotations
from typing import Optional
from datetime import date
from backend.models.book import Book
from backend.models.member import Member
from backend.models.user import User


class Loan:
    """
    Represents a book loan transaction.
    Mirrors the 'loans' table.
    """

    def __init__(
        self,
        loan_id: Optional[int],
        member: Member,
        book: Book,
        issued_by: User,
        loan_date: date,
        due_date: date,
        status: str = "Borrowed",
        return_date: Optional[date] = None,
        received_by: Optional[User] = None,
        renewal_count: int = 0,
        max_renewals_allowed: int = 2,
        fine_amount: float = 0.0,
        fine_paid_amount: float = 0.0,
        fine_outstanding_amount: float = 0.0,
        fine_status: str = "None",  # "None", "Pending", "Partially Paid", "Paid"
        notes: Optional[str] = None,
    ) -> None:
        self.__loan_id = loan_id
        self.member = member
        self.book = book
        self.issued_by = issued_by
        self.loan_date = loan_date
        self.due_date = due_date
        self.status = status
        self.return_date = return_date
        self.received_by = received_by
        self.renewal_count = renewal_count
        self.max_renewals_allowed = max_renewals_allowed
        self.fine_amount = fine_amount
        self.fine_paid_amount = fine_paid_amount
        self.fine_outstanding_amount = fine_outstanding_amount
        self.fine_status = fine_status
        self.notes = notes

    # --- id ---
    @property
    def loan_id(self) -> Optional[int]:
        return self.__loan_id

    # --- member ---
    @property
    def member(self) -> Member:
        return self.__member

    @member.setter
    def member(self, value: Member) -> None:
        if not isinstance(value, Member):
            raise TypeError("member must be a Member instance.")
        self.__member = value

    # --- book ---
    @property
    def book(self) -> Book:
        return self.__book

    @book.setter
    def book(self, value: Book) -> None:
        if not isinstance(value, Book):
            raise TypeError("book must be a Book instance.")
        self.__book = value

    # --- issued_by ---
    @property
    def issued_by(self) -> User:
        return self.__issued_by

    @issued_by.setter
    def issued_by(self, value: User) -> None:
        if not isinstance(value, User):
            raise TypeError("issued_by must be a User instance.")
        self.__issued_by = value

    # --- received_by ---
    @property
    def received_by(self) -> Optional[User]:
        return self.__received_by

    @received_by.setter
    def received_by(self, value: Optional[User]) -> None:
        if value is not None and not isinstance(value, User):
            raise TypeError("received_by must be a User instance or None.")
        self.__received_by = value

    # --- loan_date / due_date / return_date ---
    @property
    def loan_date(self) -> date:
        return self.__loan_date

    @loan_date.setter
    def loan_date(self, value: date) -> None:
        self.__loan_date = value

    @property
    def due_date(self) -> date:
        return self.__due_date

    @due_date.setter
    def due_date(self, value: date) -> None:
        self.__due_date = value

    @property
    def return_date(self) -> Optional[date]:
        return self.__return_date

    @return_date.setter
    def return_date(self, value: Optional[date]) -> None:
        self.__return_date = value

    # --- status ---
    @property
    def status(self) -> str:
        return self.__status

    @status.setter
    def status(self, value: str) -> None:
        allowed = ("Borrowed", "Returned", "Overdue")
        if value not in allowed:
            raise ValueError(f"Invalid loan status. Allowed: {allowed}")
        self.__status = value

    # --- renewal_count / max_renewals_allowed ---
    @property
    def renewal_count(self) -> int:
        return self.__renewal_count

    @renewal_count.setter
    def renewal_count(self, value: int) -> None:
        if value < 0:
            raise ValueError("Renewal count cannot be negative.")
        self.__renewal_count = value

    @property
    def max_renewals_allowed(self) -> int:
        return self.__max_renewals_allowed

    @max_renewals_allowed.setter
    def max_renewals_allowed(self, value: int) -> None:
        if value < 0:
            raise ValueError("Max renewals allowed cannot be negative.")
        self.__max_renewals_allowed = value

    # --- fines ---
    @property
    def fine_amount(self) -> float:
        return self.__fine_amount

    @fine_amount.setter
    def fine_amount(self, value: float) -> None:
        if value < 0:
            raise ValueError("Fine amount cannot be negative.")
        self.__fine_amount = float(value)

    @property
    def fine_paid_amount(self) -> float:
        return self.__fine_paid_amount

    @fine_paid_amount.setter
    def fine_paid_amount(self, value: float) -> None:
        if value < 0:
            raise ValueError("Fine paid amount cannot be negative.")
        self.__fine_paid_amount = float(value)

    @property
    def fine_outstanding_amount(self) -> float:
        return self.__fine_outstanding_amount

    @fine_outstanding_amount.setter
    def fine_outstanding_amount(self, value: float) -> None:
        if value < 0:
            raise ValueError("Fine outstanding amount cannot be negative.")
        self.__fine_outstanding_amount = float(value)

    # --- fine_status ---
    @property
    def fine_status(self) -> str:
        return self.__fine_status

    @fine_status.setter
    def fine_status(self, value: str) -> None:
        allowed = ("None", "Pending", "Partially Paid", "Paid")
        if value not in allowed:
            raise ValueError(f"Invalid fine status. Allowed: {allowed}")
        self.__fine_status = value

    # --- notes ---
    @property
    def notes(self) -> Optional[str]:
        return self.__notes

    @notes.setter
    def notes(self, value: Optional[str]) -> None:
        self.__notes = value.strip() if value else None

    # --- helpers ---
    def is_overdue(self, today: Optional[date] = None) -> bool:
        from datetime import date as _date

        if self.__status == "Returned":
            return False
        today = today or _date.today()
        return today > self.__due_date

    def to_dict(self) -> dict:
        return {
            "loan_id": self.__loan_id,
            "member_id": self.__member.member_id,
            "book_id": self.__book.book_id,
            "issued_by_user_id": self.__issued_by.user_id,
            "loan_date": self.__loan_date,
            "due_date": self.__due_date,
            "return_date": self.__return_date,
            "status": self.__status,
            "renewal_count": self.__renewal_count,
            "max_renewals_allowed": self.__max_renewals_allowed,
            "fine_amount": self.__fine_amount,
            "fine_paid_amount": self.__fine_paid_amount,
            "fine_outstanding_amount": self.__fine_outstanding_amount,
            "fine_status": self.__fine_status,
            "notes": self.__notes,
            "received_by_user_id": self.__received_by.user_id if self.__received_by else None,
        }

    def __repr__(self) -> str:
        return f"<Loan id={self.__loan_id} member={self.__member.full_name!r} book={self.__book.title!r} status={self.__status}>"
