# backend/models/member.py

from __future__ import annotations
from typing import Optional


class Member:
    """
    Represents a library member (student/staff).
    Mirrors the 'members' table.
    """

    def __init__(
        self,
        member_id: Optional[int],
        student_id: str,
        first_name: str,
        last_name: str,
        email: str,
        phone_number: Optional[str] = None,
        faculty: Optional[str] = None,
        department: Optional[str] = None,
        programme: Optional[str] = None,
        level_of_study: Optional[str] = None,
        membership_status: str = "Active",
        max_allowed_loans: int = 3,
        address: Optional[str] = None,
    ) -> None:
        self.__member_id = member_id
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone_number = phone_number
        self.faculty = faculty
        self.department = department
        self.programme = programme
        self.level_of_study = level_of_study
        self.membership_status = membership_status
        self.max_allowed_loans = max_allowed_loans
        self.address = address

    # --- id ---
    @property
    def member_id(self) -> Optional[int]:
        return self.__member_id

    # --- student_id ---
    @property
    def student_id(self) -> str:
        return self.__student_id

    @student_id.setter
    def student_id(self, value: str) -> None:
        if not value:
            raise ValueError("Student ID cannot be empty.")
        self.__student_id = value.strip()

    # --- first_name ---
    @property
    def first_name(self) -> str:
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str) -> None:
        if not value:
            raise ValueError("First name cannot be empty.")
        self.__first_name = value.strip()

    # --- last_name ---
    @property
    def last_name(self) -> str:
        return self.__last_name

    @last_name.setter
    def last_name(self, value: str) -> None:
        if not value:
            raise ValueError("Last name cannot be empty.")
        self.__last_name = value.strip()

    # --- email ---
    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, value: str) -> None:
        if "@" not in value:
            raise ValueError("Invalid member email address.")
        self.__email = value.strip()

    # --- phone_number ---
    @property
    def phone_number(self) -> Optional[str]:
        return self.__phone_number

    @phone_number.setter
    def phone_number(self, value: Optional[str]) -> None:
        self.__phone_number = value.strip() if value else None

    # --- faculty / department / programme / level ---
    @property
    def faculty(self) -> Optional[str]:
        return self.__faculty

    @faculty.setter
    def faculty(self, value: Optional[str]) -> None:
        self.__faculty = value.strip() if value else None

    @property
    def department(self) -> Optional[str]:
        return self.__department

    @department.setter
    def department(self, value: Optional[str]) -> None:
        self.__department = value.strip() if value else None

    @property
    def programme(self) -> Optional[str]:
        return self.__programme

    @programme.setter
    def programme(self, value: Optional[str]) -> None:
        self.__programme = value.strip() if value else None

    @property
    def level_of_study(self) -> Optional[str]:
        return self.__level_of_study

    @level_of_study.setter
    def level_of_study(self, value: Optional[str]) -> None:
        self.__level_of_study = value.strip() if value else None

    # --- membership_status ---
    @property
    def membership_status(self) -> str:
        return self.__membership_status

    @membership_status.setter
    def membership_status(self, value: str) -> None:
        if value not in ("Active", "Suspended", "Expired"):
            # you can adjust allowed statuses to match your DB
            raise ValueError("Invalid membership status.")
        self.__membership_status = value

    # --- max_allowed_loans ---
    @property
    def max_allowed_loans(self) -> int:
        return self.__max_allowed_loans

    @max_allowed_loans.setter
    def max_allowed_loans(self, value: int) -> None:
        if value < 0:
            raise ValueError("Max allowed loans cannot be negative.")
        self.__max_allowed_loans = value

    # --- address ---
    @property
    def address(self) -> Optional[str]:
        return self.__address

    @address.setter
    def address(self, value: Optional[str]) -> None:
        self.__address = value.strip() if value else None

    # --- helpers ---
    @property
    def full_name(self) -> str:
        return f"{self.__first_name} {self.__last_name}"

    def to_dict(self) -> dict:
        return {
            "member_id": self.__member_id,
            "student_id": self.__student_id,
            "first_name": self.__first_name,
            "last_name": self.__last_name,
            "email": self.__email,
            "phone_number": self.__phone_number,
            "faculty": self.__faculty,
            "department": self.__department,
            "programme": self.__programme,
            "level_of_study": self.__level_of_study,
            "membership_status": self.__membership_status,
            "max_allowed_loans": self.__max_allowed_loans,
            "address": self.__address,
        }

    def __repr__(self) -> str:
        return f"<Member id={self.__member_id} name={self.full_name!r} status={self.__membership_status}>"
