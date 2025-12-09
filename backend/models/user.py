# backend/models/user.py

from __future__ import annotations
from typing import Optional
from backend.models.role import Role


class User:
    """
    Represents a system user account.
    Mirrors the 'users' table in the database.
    """

    def __init__(
        self,
        user_id: Optional[int],
        username: str,
        email: str,
        password_hash: str,
        role: Role,
        is_active: bool = True,
        phone_number: str | None = None,
    ) -> None:
        self.__user_id = user_id
        self.username = username          # goes through setter
        self.email = email                # goes through setter
        self.__password_hash = password_hash
        self.__role = role
        self.__is_active = is_active
        self.__phone_number = phone_number

    # --- id (read-only) ---
    @property
    def user_id(self) -> Optional[int]:
        return self.__user_id

    # --- username ---
    @property
    def username(self) -> str:
        return self.__username

    @username.setter
    def username(self, value: str) -> None:
        if not value or len(value) < 3:
            raise ValueError("Username must be at least 3 characters.")
        self.__username = value.strip()

    # --- email ---
    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, value: str) -> None:
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self.__email = value.strip()

    # --- password_hash (no getter: we don't reveal it) ---
    def set_password_hash(self, password_hash: str) -> None:
        if not password_hash:
            raise ValueError("Password hash cannot be empty.")
        self.__password_hash = password_hash

    @property
    def password_hash(self) -> str:
        """Read-only access to underlying password hash."""
        return self.__password_hash


    # Might add a check_password() later that compares hashes

    # --- role ---
    @property
    def role(self) -> Role:
        return self.__role

    @role.setter
    def role(self, value: Role) -> None:
        if not isinstance(value, Role):
            raise TypeError("role must be a Role instance.")
        self.__role = value

    # --- is_active ---
    @property
    def is_active(self) -> bool:
        return self.__is_active

    @is_active.setter
    def is_active(self, value: bool) -> None:
        self.__is_active = bool(value)

    # --- phone_number ---
    @property
    def phone_number(self) -> Optional[str]:
        return self.__phone_number

    @phone_number.setter
    def phone_number(self, value: Optional[str]) -> None:
        self.__phone_number = value.strip() if value else None

    # --- helpers ---
    def is_admin(self) -> bool:
        return self.__role.can_manage_users

    def to_dict(self) -> dict:
        return {
            "user_id": self.__user_id,
            "username": self.__username,
            "email": self.__email,
            "role_id": self.__role.role_id,
            "is_active": self.__is_active,
            "phone_number": self.__phone_number,
        }

    def __repr__(self) -> str:
        return f"<User id={self.__user_id} username={self.__username!r} role={self.__role.name!r}>"
