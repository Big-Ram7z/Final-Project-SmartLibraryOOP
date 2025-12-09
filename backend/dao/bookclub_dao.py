# backend/dao/bookclub_dao.py

from __future__ import annotations
from typing import List, Dict

from database.connection import get_connection


class BookClubDAO:
    """
    Data access object for book club and club-membership operations.
    """

    def get_book_clubs(self) -> List[Dict]:
        """
        Returns all book clubs with membership count.

        Uses book_clubs + book_club_membership_view:
          book_club_id, club_name, focus_genre,
          meeting_day, meeting_time, meeting_frequency,
          meeting_location, club_status, total_members
        """
        sql = """
            SELECT
                bc.book_club_id,
                bc.club_name,
                bc.focus_genre,
                bc.meeting_day,
                bc.meeting_time,
                bc.meeting_frequency,
                bc.meeting_location,
                bc.club_status,
                COALESCE(bcm.total_members, 0) AS total_members
            FROM book_clubs bc
            LEFT JOIN book_club_membership_view bcm
                ON bcm.book_club_id = bc.book_club_id
            ORDER BY bc.club_name;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()

        return rows

    def search_book_clubs(self, term: str) -> List[Dict]:
        """
        Search clubs by name (case-insensitive).
        """
        like_term = f"%{term.lower()}%"

        sql = """
            SELECT
                bc.book_club_id,
                bc.club_name,
                bc.focus_genre,
                bc.meeting_day,
                bc.meeting_time,
                bc.meeting_frequency,
                bc.meeting_location,
                bc.club_status,
                COALESCE(bcm.total_members, 0) AS total_members
            FROM book_clubs bc
            LEFT JOIN book_club_membership_view bcm
                ON bcm.book_club_id = bc.book_club_id
            WHERE LOWER(bc.club_name) LIKE %s
            ORDER BY bc.club_name;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (like_term,))
                rows = cur.fetchall()

        return rows

    def get_members_for_club(self, book_club_id: int) -> List[Dict]:
        """
        Returns all members in a given club.

        Columns:
          member_id, student_id, full_name, joined_at,
          is_club_admin, membership_status
        """
        sql = """
            SELECT
                m.member_id,
                m.student_id,
                m.first_name || ' ' || m.last_name AS full_name,
                bcm.joined_at,
                bcm.is_club_admin,
                bcm.membership_status
            FROM book_club_members bcm
            JOIN members m
                ON m.member_id = bcm.member_id
            WHERE bcm.book_club_id = %s
            ORDER BY m.last_name, m.first_name;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (book_club_id,))
                rows = cur.fetchall()

        return rows
