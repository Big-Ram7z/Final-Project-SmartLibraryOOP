# backend/services/auth_service.py

from __future__ import annotations
from typing import Optional, Tuple

from backend.dao.user_dao import UserDAO
from backend.models.user import User


class AuthService:
    """
    High-level authentication service.

    NOTE (for this project):
    - Your sample data uses placeholder values like 'hashed_admin_pw'.
    - For simplicity, this service treats the stored password_hash as the
      actual password string.
    - So to log in 'admin', you would use password='hashed_admin_pw'.

    In a real system, we would:
    - Hash the plain password with a salt
    - Compare against password_hash securely.
    """

    def __init__(self, user_dao: Optional[UserDAO] = None) -> None:
        self._user_dao = user_dao or UserDAO()

    def login(self, username: str, password: str) -> Tuple[bool, Optional[User], str]:
        """
        Attempts to log in a user.

        Returns (success_flag, user_or_None, message).
        """
        user = self._user_dao.get_user_by_username(username)
        if user is None:
            return False, None, "User not found."

        if not user.is_active:
            return False, None, "User account is not active."

        # SIMPLE CHECK (assignment-level): password must match password_hash exactly
        if password != user.password_hash:
            return False, None, "Invalid password."

        return True, user, "Login successful."

    def user_can_manage_loans(self, user: User) -> bool:
        """
        Convenience method: check if user's role allows managing loans.
        """
        return bool(user.role and user.role.can_manage_loans)
