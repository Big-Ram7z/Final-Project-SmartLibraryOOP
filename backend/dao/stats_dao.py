# backend/dao/stats_dao.py

from __future__ import annotations

from typing import Dict

from database.connection import get_connection


class StatsDAO:
    """
    Simple data-access object for high-level counts used on the dashboard.
    """

    def get_dashboard_stats(self) -> Dict[str, int]:
        """
        Returns a dict with:
          - total_books
          - active_loans  (status = 'Borrowed')
          - overdue_loans (status = 'Overdue')
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                # Total books
                cur.execute("SELECT COUNT(*) FROM books;")
                total_books = cur.fetchone()[0]

                # Active loans
                cur.execute(
                    "SELECT COUNT(*) FROM loans WHERE status = 'Borrowed';"
                )
                active_loans = cur.fetchone()[0]

                # Overdue loans
                cur.execute(
                    "SELECT COUNT(*) FROM loans WHERE status = 'Overdue';"
                )
                overdue_loans = cur.fetchone()[0]

        return {
            "total_books": total_books,
            "active_loans": active_loans,
            "overdue_loans": overdue_loans,
        }
