# backend/dao/member_dao.py

from __future__ import annotations
from typing import List, Optional

from database.connection import get_connection
from backend.models.member import Member


class MemberDAO:
    """Data access object for Member-related operations."""

    # =========================
    # READ METHODS (you already had these)
    # =========================

    def get_all_members(self) -> List[Member]:
        sql = """
            SELECT
                member_id,
                student_id,
                first_name,
                last_name,
                email,
                phone_number,
                faculty,
                department,
                programme,
                level_of_study,
                membership_status,
                max_allowed_loans,
                address_line1,
                address_line2,
                city,
                country
            FROM members
            ORDER BY last_name, first_name;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()

        members: List[Member] = []
        for row in rows:
            # Combine address fields into one string for the model
            address_parts = [
                row["address_line1"],
                row["address_line2"],
                row["city"],
                row["country"],
            ]
            address = ", ".join(
                part for part in address_parts if part is not None and part != ""
            )

            members.append(
                Member(
                    member_id=row["member_id"],
                    student_id=row["student_id"],
                    first_name=row["first_name"],
                    last_name=row["last_name"],
                    email=row["email"],
                    phone_number=row["phone_number"],
                    faculty=row["faculty"],
                    department=row["department"],
                    programme=row["programme"],
                    level_of_study=row["level_of_study"],
                    membership_status=row["membership_status"],
                    max_allowed_loans=row["max_allowed_loans"],
                    address=address or None,
                )
            )
        return members

    def get_member_by_id(self, member_id: int) -> Optional[Member]:
        sql = """
            SELECT
                member_id,
                student_id,
                first_name,
                last_name,
                email,
                phone_number,
                faculty,
                department,
                programme,
                level_of_study,
                membership_status,
                max_allowed_loans,
                address_line1,
                address_line2,
                city,
                country
            FROM members
            WHERE member_id = %s;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (member_id,))
                row = cur.fetchone()

        if not row:
            return None

        address_parts = [
            row["address_line1"],
            row["address_line2"],
            row["city"],
            row["country"],
        ]
        address = ", ".join(
            part for part in address_parts if part is not None and part != ""
        )

        return Member(
            member_id=row["member_id"],
            student_id=row["student_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            email=row["email"],
            phone_number=row["phone_number"],
            faculty=row["faculty"],
            department=row["department"],
            programme=row["programme"],
            level_of_study=row["level_of_study"],
            membership_status=row["membership_status"],
            max_allowed_loans=row["max_allowed_loans"],
            address=address or None,
        )

    def find_member_by_student_id(self, student_id: str) -> Optional[Member]:
        sql = """
            SELECT
                member_id,
                student_id,
                first_name,
                last_name,
                email,
                phone_number,
                faculty,
                department,
                programme,
                level_of_study,
                membership_status,
                max_allowed_loans,
                address_line1,
                address_line2,
                city,
                country
            FROM members
            WHERE student_id = %s;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (student_id,))
                row = cur.fetchone()

        if not row:
            return None

        address_parts = [
            row["address_line1"],
            row["address_line2"],
            row["city"],
            row["country"],
        ]
        address = ", ".join(
            part for part in address_parts if part is not None and part != ""
        )

        return Member(
            member_id=row["member_id"],
            student_id=row["student_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            email=row["email"],
            phone_number=row["phone_number"],
            faculty=row["faculty"],
            department=row["department"],
            programme=row["programme"],
            level_of_study=row["level_of_study"],
            membership_status=row["membership_status"],
            max_allowed_loans=row["max_allowed_loans"],
            address=address or None,
        )

    # =========================
    # NEW: CREATE / UPDATE / DEACTIVATE
    # =========================

    def create_member(self, member: Member) -> int:
        """
        Inserts a new member into the database and returns the new member_id.
        We only set the key fields; others can stay NULL / default.
        """
        sql = """
            INSERT INTO members (
                student_id,
                first_name,
                last_name,
                email,
                phone_number,
                faculty,
                department,
                programme,
                level_of_study,
                membership_start_date,
                membership_status,
                max_allowed_loans
            )
            VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s,
                CURRENT_DATE,
                %s,
                %s
            )
            RETURNING member_id;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    (
                        member.student_id,
                        member.first_name,
                        member.last_name,
                        member.email,
                        member.phone_number,
                        member.faculty,
                        member.department,
                        member.programme,
                        member.level_of_study,
                        member.membership_status,
                        member.max_allowed_loans,
                    ),
                )
                row = cur.fetchone()
            conn.commit()

        return row["member_id"]

    def update_member(self, member: Member) -> None:
        """
        Updates an existing member's basic details.
        """
        sql = """
            UPDATE members
            SET
                student_id = %s,
                first_name = %s,
                last_name = %s,
                email = %s,
                phone_number = %s,
                faculty = %s,
                department = %s,
                programme = %s,
                level_of_study = %s,
                membership_status = %s,
                max_allowed_loans = %s,
                updated_at = NOW()
            WHERE member_id = %s;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    (
                        member.student_id,
                        member.first_name,
                        member.last_name,
                        member.email,
                        member.phone_number,
                        member.faculty,
                        member.department,
                        member.programme,
                        member.level_of_study,
                        member.membership_status,
                        member.max_allowed_loans,
                        member.member_id,
                    ),
                )
            conn.commit()

    def deactivate_member(self, member_id: int) -> None:
        """
        Soft-delete: mark a member as Inactive.
        This is safer than deleting rows.
        """
        sql = """
            UPDATE members
            SET membership_status = 'Inactive',
                updated_at = NOW()
            WHERE member_id = %s;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (member_id,))
            conn.commit()
