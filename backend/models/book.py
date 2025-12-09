# backend/models/book.py

from __future__ import annotations
from typing import Optional


class Book:
    """
    Represents a physical or digital book in the library.
    Mirrors key fields from the 'books' table.
    """

    def __init__(
        self,
        book_id: Optional[int],
        title: str,
        publication_year: Optional[int] = None,
        total_copies: int = 1,
        available_copies: int = 1,
        shelf_location: str | None = None,
        call_number: str | None = None,
        language: str | None = None,
        is_reference_only: bool = False,
    ) -> None:
        self.__book_id = book_id
        self.title = title
        self.publication_year = publication_year
        self.total_copies = total_copies
        self.available_copies = available_copies
        self.shelf_location = shelf_location
        self.call_number = call_number
        self.language = language
        self.is_reference_only = is_reference_only

    # --- id ---
    @property
    def book_id(self) -> Optional[int]:
        return self.__book_id

    # --- title ---
    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str) -> None:
        if not value:
            raise ValueError("Book title cannot be empty.")
        self.__title = value.strip()

    # --- publication_year ---
    @property
    def publication_year(self) -> Optional[int]:
        return self.__publication_year

    @publication_year.setter
    def publication_year(self, value: Optional[int]) -> None:
        if value is not None and value < 0:
            raise ValueError("Publication year must be positive.")
        self.__publication_year = value

    # --- total_copies ---
    @property
    def total_copies(self) -> int:
        return self.__total_copies

    @total_copies.setter
    def total_copies(self, value: int) -> None:
        if value < 0:
            raise ValueError("Total copies cannot be negative.")
        self.__total_copies = value
        # Keep available_copies in range if already set
        if hasattr(self, "_Book__available_copies"):
            if self.__available_copies > value:
                self.__available_copies = value

    # --- available_copies ---
    @property
    def available_copies(self) -> int:
        return self.__available_copies

    @available_copies.setter
    def available_copies(self, value: int) -> None:
        if value < 0:
            raise ValueError("Available copies cannot be negative.")
        self.__available_copies = value

    # --- simple public attributes (no heavy validation needed) ---
    @property
    def shelf_location(self) -> Optional[str]:
        return self.__shelf_location

    @shelf_location.setter
    def shelf_location(self, value: Optional[str]) -> None:
        self.__shelf_location = value.strip() if value else None

    @property
    def call_number(self) -> Optional[str]:
        return self.__call_number

    @call_number.setter
    def call_number(self, value: Optional[str]) -> None:
        self.__call_number = value.strip() if value else None

    @property
    def language(self) -> Optional[str]:
        return self.__language

    @language.setter
    def language(self, value: Optional[str]) -> None:
        self.__language = value.strip() if value else None

    @property
    def is_reference_only(self) -> bool:
        return self.__is_reference_only

    @is_reference_only.setter
    def is_reference_only(self, value: bool) -> None:
        self.__is_reference_only = bool(value)

    # --- helpers ---
    def is_available(self) -> bool:
        return self.__available_copies > 0 and not self.__is_reference_only

    def to_dict(self) -> dict:
        return {
            "book_id": self.__book_id,
            "title": self.__title,
            "publication_year": self.__publication_year,
            "total_copies": self.__total_copies,
            "available_copies": self.__available_copies,
            "shelf_location": self.__shelf_location,
            "call_number": self.__call_number,
            "language": self.__language,
            "is_reference_only": self.__is_reference_only,
        }

    def __repr__(self) -> str:
        return f"<Book id={self.__book_id} title={self.__title!r} available={self.__available_copies}/{self.__total_copies}>"
