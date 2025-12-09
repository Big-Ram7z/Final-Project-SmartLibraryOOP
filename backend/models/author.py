# backend/models/author.py

from __future__ import annotations
from typing import Optional


class Author:
    """
    Represents a book author.
    Mirrors the 'authors' table.
    """

    def __init__(
        self,
        author_id: Optional[int],
        first_name: str,
        last_name: str,
        nationality: Optional[str] = None,
        gender: Optional[str] = None,
        date_of_birth: Optional[str] = None,  # keep as string for simplicity (YYYY-MM-DD)
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        short_bio: Optional[str] = None,
    ) -> None:
        self.__author_id = author_id
        self.first_name = first_name
        self.last_name = last_name
        self.nationality = nationality
        self.gender = gender
        self.date_of_birth = date_of_birth
        self.email = email
        self.phone_number = phone_number
        self.short_bio = short_bio

    # --- id ---
    @property
    def author_id(self) -> Optional[int]:
        return self.__author_id

    # --- first_name ---
    @property
    def first_name(self) -> str:
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str) -> None:
        if not value:
            raise ValueError("Author first name cannot be empty.")
        self.__first_name = value.strip()

    # --- last_name ---
    @property
    def last_name(self) -> str:
        return self.__last_name

    @last_name.setter
    def last_name(self, value: str) -> None:
        if not value:
            raise ValueError("Author last name cannot be empty.")
        self.__last_name = value.strip()

    # --- nationality ---
    @property
    def nationality(self) -> Optional[str]:
        return self.__nationality

    @nationality.setter
    def nationality(self, value: Optional[str]) -> None:
        self.__nationality = value.strip() if value else None

    # --- gender ---
    @property
    def gender(self) -> Optional[str]:
        return self.__gender

    @gender.setter
    def gender(self, value: Optional[str]) -> None:
        self.__gender = value.strip() if value else None

    # --- date_of_birth ---
    @property
    def date_of_birth(self) -> Optional[str]:
        return self.__date_of_birth

    @date_of_birth.setter
    def date_of_birth(self, value: Optional[str]) -> None:
        # you could add format checks here if you want
        self.__date_of_birth = value

    # --- email ---
    @property
    def email(self) -> Optional[str]:
        return self.__email

    @email.setter
    def email(self, value: Optional[str]) -> None:
        if value and "@" not in value:
            raise ValueError("Invalid author email address.")
        self.__email = value.strip() if value else None

    # --- phone_number ---
    @property
    def phone_number(self) -> Optional[str]:
        return self.__phone_number

    @phone_number.setter
    def phone_number(self, value: Optional[str]) -> None:
        self.__phone_number = value.strip() if value else None

    # --- short_bio ---
    @property
    def short_bio(self) -> Optional[str]:
        return self.__short_bio

    @short_bio.setter
    def short_bio(self, value: Optional[str]) -> None:
        self.__short_bio = value.strip() if value else None

    # --- helpers ---
    @property
    def full_name(self) -> str:
        return f"{self.__first_name} {self.__last_name}"

    def to_dict(self) -> dict:
        return {
            "author_id": self.__author_id,
            "first_name": self.__first_name,
            "last_name": self.__last_name,
            "nationality": self.__nationality,
            "gender": self.__gender,
            "date_of_birth": self.__date_of_birth,
            "email": self.__email,
            "phone_number": self.__phone_number,
            "short_bio": self.__short_bio,
        }

    def __repr__(self) -> str:
        return f"<Author id={self.__author_id} name={self.full_name!r}>"
