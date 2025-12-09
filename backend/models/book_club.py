# backend/models/book_club.py

from __future__ import annotations
from typing import Optional


class BookClub:
    """
    Represents a book club / reading group.
    Mirrors the 'book_clubs' table.
    """

    def __init__(
        self,
        book_club_id: Optional[int],
        club_name: str,
        description: Optional[str] = None,
        focus_genre: Optional[str] = None,
        meeting_day: Optional[str] = None,
        meeting_time: Optional[str] = None,        # e.g. "17:00"
        meeting_frequency: Optional[str] = None,   # e.g. "Weekly"
        meeting_location: Optional[str] = None,
        club_status: str = "Active",
    ) -> None:
        self.__book_club_id = book_club_id
        self.club_name = club_name
        self.description = description
        self.focus_genre = focus_genre
        self.meeting_day = meeting_day
        self.meeting_time = meeting_time
        self.meeting_frequency = meeting_frequency
        self.meeting_location = meeting_location
        self.club_status = club_status

    @property
    def book_club_id(self) -> Optional[int]:
        return self.__book_club_id

    @property
    def club_name(self) -> str:
        return self.__club_name

    @club_name.setter
    def club_name(self, value: str) -> None:
        if not value:
            raise ValueError("Book club name cannot be empty.")
        self.__club_name = value.strip()

    @property
    def description(self) -> Optional[str]:
        return self.__description

    @description.setter
    def description(self, value: Optional[str]) -> None:
        self.__description = value.strip() if value else None

    @property
    def focus_genre(self) -> Optional[str]:
        return self.__focus_genre

    @focus_genre.setter
    def focus_genre(self, value: Optional[str]) -> None:
        self.__focus_genre = value.strip() if value else None

    @property
    def meeting_day(self) -> Optional[str]:
        return self.__meeting_day

    @meeting_day.setter
    def meeting_day(self, value: Optional[str]) -> None:
        self.__meeting_day = value.strip() if value else None

    @property
    def meeting_time(self) -> Optional[str]:
        return self.__meeting_time

    @meeting_time.setter
    def meeting_time(self, value: Optional[str]) -> None:
        self.__meeting_time = value.strip() if value else None

    @property
    def meeting_frequency(self) -> Optional[str]:
        return self.__meeting_frequency

    @meeting_frequency.setter
    def meeting_frequency(self, value: Optional[str]) -> None:
        self.__meeting_frequency = value.strip() if value else None

    @property
    def meeting_location(self) -> Optional[str]:
        return self.__meeting_location

    @meeting_location.setter
    def meeting_location(self, value: Optional[str]) -> None:
        self.__meeting_location = value.strip() if value else None

    @property
    def club_status(self) -> str:
        return self.__club_status

    @club_status.setter
    def club_status(self, value: str) -> None:
        if value not in ("Active", "Inactive", "Archived"):
            raise ValueError("Invalid club status.")
        self.__club_status = value

    def to_dict(self) -> dict:
        return {
            "book_club_id": self.__book_club_id,
            "club_name": self.__club_name,
            "description": self.__description,
            "focus_genre": self.__focus_genre,
            "meeting_day": self.__meeting_day,
            "meeting_time": self.__meeting_time,
            "meeting_frequency": self.__meeting_frequency,
            "meeting_location": self.__meeting_location,
            "club_status": self.__club_status,
        }

    def __repr__(self) -> str:
        return f"<BookClub id={self.__book_club_id} name={self.__club_name!r} status={self.__club_status}>"
