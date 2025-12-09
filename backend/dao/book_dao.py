# backend/dao/book_dao.py

from __future__ import annotations
from typing import List, Optional

from database.connection import get_connection
from backend.models.book import Book


class BookDAO:
    """Data access object for Book-related operations."""

    def get_all_books(self) -> List[Book]:
        sql = """
            SELECT
                book_id,
                title,
                publication_year,
                total_copies,
                available_copies,
                shelf_location,
                call_number,
                language,
                is_reference_only
            FROM books
            ORDER BY title;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
                rows = cur.fetchall()

        books: List[Book] = []
        for row in rows:
            books.append(
                Book(
                    book_id=row["book_id"],
                    title=row["title"],
                    publication_year=row["publication_year"],
                    total_copies=row["total_copies"],
                    available_copies=row["available_copies"],
                    shelf_location=row["shelf_location"],
                    call_number=row["call_number"],
                    language=row["language"],
                    is_reference_only=row["is_reference_only"],
                )
            )
        return books

    def get_book_by_id(self, book_id: int) -> Optional[Book]:
        sql = """
            SELECT
                book_id,
                title,
                publication_year,
                total_copies,
                available_copies,
                shelf_location,
                call_number,
                language,
                is_reference_only
            FROM books
            WHERE book_id = %s;
        """
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (book_id,))
                row = cur.fetchone()

        if not row:
            return None

        return Book(
            book_id=row["book_id"],
            title=row["title"],
            publication_year=row["publication_year"],
            total_copies=row["total_copies"],
            available_copies=row["available_copies"],
            shelf_location=row["shelf_location"],
            call_number=row["call_number"],
            language=row["language"],
            is_reference_only=row["is_reference_only"],
        )

    def find_books_by_title(self, search_term: str) -> List[Book]:
        """
        Case-insensitive search by title using ILIKE.
        """
        sql = """
            SELECT
                book_id,
                title,
                publication_year,
                total_copies,
                available_copies,
                shelf_location,
                call_number,
                language,
                is_reference_only
            FROM books
            WHERE title ILIKE %s
            ORDER BY title;
        """
        pattern = f"%{search_term}%"
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (pattern,))
                rows = cur.fetchall()

        return [
            Book(
                book_id=row["book_id"],
                title=row["title"],
                publication_year=row["publication_year"],
                total_copies=row["total_copies"],
                available_copies=row["available_copies"],
                shelf_location=row["shelf_location"],
                call_number=row["call_number"],
                language=row["language"],
                is_reference_only=row["is_reference_only"],
            )
            for row in rows
        ]

    def find_books_by_author_name(self, author_name: str) -> List[Book]:
        """
        Uses the join between books, book_authors, and authors.
        """
        sql = """
            SELECT DISTINCT
                b.book_id,
                b.title,
                b.publication_year,
                b.total_copies,
                b.available_copies,
                b.shelf_location,
                b.call_number,
                b.language,
                b.is_reference_only
            FROM books b
            JOIN book_authors ba ON ba.book_id = b.book_id
            JOIN authors a ON a.author_id = ba.author_id
            WHERE (a.first_name || ' ' || a.last_name) ILIKE %s
               OR a.first_name ILIKE %s
               OR a.last_name ILIKE %s
            ORDER BY b.title;
        """
        pattern = f"%{author_name}%"
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (pattern, pattern, pattern))
                rows = cur.fetchall()

        return [
            Book(
                book_id=row["book_id"],
                title=row["title"],
                publication_year=row["publication_year"],
                total_copies=row["total_copies"],
                available_copies=row["available_copies"],
                shelf_location=row["shelf_location"],
                call_number=row["call_number"],
                language=row["language"],
                is_reference_only=row["is_reference_only"],
            )
            for row in rows
        ]
