# backend/models/role.py

class Role:
    """
    Represents a user role in the SmartLibrary system.
    Mirrors the 'roles' table in the database.
    """

    def __init__(
        self,
        role_id: int | None,
        name: str,
        description: str = "",
        can_manage_books: bool = False,
        can_manage_members: bool = False,
        can_manage_loans: bool = False,
        can_manage_book_clubs: bool = False,
        can_manage_users: bool = False,
        can_run_reports: bool = False,
    ) -> None:
        self.__role_id = role_id
        self.__name = name
        self.__description = description
        self.__can_manage_books = can_manage_books
        self.__can_manage_members = can_manage_members
        self.__can_manage_loans = can_manage_loans
        self.__can_manage_book_clubs = can_manage_book_clubs
        self.__can_manage_users = can_manage_users
        self.__can_run_reports = can_run_reports

    # --- id is read-only (set by DB) ---
    @property
    def role_id(self) -> int | None:
        return self.__role_id

    # --- name ---
    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        if not value:
            raise ValueError("Role name cannot be empty.")
        self.__name = value

    # --- description ---
    @property
    def description(self) -> str:
        return self.__description

    @description.setter
    def description(self, value: str) -> None:
        self.__description = value or ""

    # --- permissions (booleans) ---
    @property
    def can_manage_books(self) -> bool:
        return self.__can_manage_books

    @can_manage_books.setter
    def can_manage_books(self, value: bool) -> None:
        self.__can_manage_books = bool(value)

    @property
    def can_manage_members(self) -> bool:
        return self.__can_manage_members

    @can_manage_members.setter
    def can_manage_members(self, value: bool) -> None:
        self.__can_manage_members = bool(value)

    @property
    def can_manage_loans(self) -> bool:
        return self.__can_manage_loans

    @can_manage_loans.setter
    def can_manage_loans(self, value: bool) -> None:
        self.__can_manage_loans = bool(value)

    @property
    def can_manage_book_clubs(self) -> bool:
        return self.__can_manage_book_clubs

    @can_manage_book_clubs.setter
    def can_manage_book_clubs(self, value: bool) -> None:
        self.__can_manage_book_clubs = bool(value)

    @property
    def can_manage_users(self) -> bool:
        return self.__can_manage_users

    @can_manage_users.setter
    def can_manage_users(self, value: bool) -> None:
        self.__can_manage_users = bool(value)

    @property
    def can_run_reports(self) -> bool:
        return self.__can_run_reports

    @can_run_reports.setter
    def can_run_reports(self, value: bool) -> None:
        self.__can_run_reports = bool(value)

    # --- helpers ---
    def to_dict(self) -> dict:
        return {
            "role_id": self.__role_id,
            "name": self.__name,
            "description": self.__description,
            "can_manage_books": self.__can_manage_books,
            "can_manage_members": self.__can_manage_members,
            "can_manage_loans": self.__can_manage_loans,
            "can_manage_book_clubs": self.__can_manage_book_clubs,
            "can_manage_users": self.__can_manage_users,
            "can_run_reports": self.__can_run_reports,
        }

    def __repr__(self) -> str:
        return f"<Role id={self.__role_id} name={self.__name!r}>"
