from __future__ import annotations
from typing import Optional

from database.connection import get_connection
from backend.models.role import Role
from backend.models.user import User


class UserDAO:
    """Data access for users + roles (authentication)."""

    def get_user_by_username(self, username: str) -> Optional[User]:
        """
        Returns a User object (with Role) for a given username,
        or None if not found.
        """
        sql = """
            SELECT
                u.user_id,
                u.username,
                u.email,
                u.password_hash,
                u.status,          -- <- text status
                u.phone_number,
                r.role_id,
                r.role_name AS role_name,         -- <- correct column name
                r.description AS role_description,
                r.can_manage_books,
                r.can_manage_members,
                r.can_manage_loans,
                r.can_manage_book_clubs,
                r.can_manage_users,
                r.can_run_reports
            FROM users u
            JOIN roles r ON r.role_id = u.role_id
            WHERE u.username = %s;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (username,))
                row = cur.fetchone()

        if not row:
            return None

        role = Role(
            role_id=row["role_id"],
            name=row["role_name"],              # maps to Role.name
            description=row["role_description"],
            can_manage_books=row["can_manage_books"],
            can_manage_members=row["can_manage_members"],
            can_manage_loans=row["can_manage_loans"],
            can_manage_book_clubs=row["can_manage_book_clubs"],
            can_manage_users=row["can_manage_users"],
            can_run_reports=row["can_run_reports"],
        )

        # Convert status text -> boolean
        is_active = (row["status"] == "Active")

        user = User(
            user_id=row["user_id"],
            username=row["username"],
            email=row["email"],
            password_hash=row["password_hash"],
            role=role,
            is_active=is_active,
            phone_number=row["phone_number"],
        )
        return user
