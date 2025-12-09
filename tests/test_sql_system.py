# tests/test_sql_system.py
"""
Advanced sanity test for SmartLibrary SQL layer:

- Functions:
    * calculate_due_date
    * get_active_loans_count
    * check_loan_limit

- Triggers:
    * BEFORE INSERT ON loans (trg_before_insert_loan)
    * AFTER INSERT/UPDATE ON loans (trg_after_loan_change)

- Views:
    * active_loans_view
    * overdue_loans_view
    * member_borrowing_summary_view
    * book_popularity_view
    * book_club_membership_view

Run from project root with:
    python -m tests.test_sql_system
"""

from datetime import date
from database.connection import get_connection


def test_functions():
    print("=== 1) TESTING FUNCTIONS ===")

    with get_connection() as conn:
        with conn.cursor() as cur:
            # 1) calculate_due_date
            print("- calculate_due_date()")
            cur.execute("SELECT calculate_due_date(%s, %s) AS due;", (date.today(), 7))
            row = cur.fetchone()
            print("  Today:", date.today(), "Due:", row["due"])

            # 2) get_active_loans_count for member 1 (Ramadan)
            print("- get_active_loans_count(member_id = 1)")
            cur.execute("SELECT get_active_loans_count(%s) AS active_loans;", (1,))
            row = cur.fetchone()
            print("  Active loans for member 1:", row["active_loans"])

            # 3) check_loan_limit for member 1
            print("- check_loan_limit(member_id = 1)")
            cur.execute("SELECT check_loan_limit(%s) AS can_borrow;", (1,))
            row = cur.fetchone()
            print("  Can member 1 borrow another book?:", row["can_borrow"])

    print()


def test_triggers():
    print("=== 2) TESTING TRIGGERS (loans + books availability) ===")

    member_id = 1          # Ramadan (from your sample data)
    book_id = 1            # 'Things Fall Apart' (has available_copies > 0)
    issued_by_user_id = 2  # 'librarian1'

    with get_connection() as conn:
        with conn.cursor() as cur:
            # 1) Check current available_copies
            cur.execute(
                """
                SELECT book_id, title, total_copies, available_copies
                FROM books
                WHERE book_id = %s;
                """,
                (book_id,),
            )
            before = cur.fetchone()
            print(f"- Book BEFORE loan: {before['title']!r}")
            print(
                f"  total_copies={before['total_copies']}, "
                f"available_copies={before['available_copies']}"
            )

            # 2) Insert a new loan WITHOUT setting loan_date / due_date / status
            #    -> BEFORE INSERT trigger should:
            #       * set loan_date
            #       * set due_date via calculate_due_date
            #       * check loan limit & availability
            #    -> AFTER INSERT trigger should:
            #       * decrease available_copies by 1
            print("- Inserting a new loan (letting triggers handle dates & availability)...")
            cur.execute(
                """
                INSERT INTO loans (member_id, book_id, issued_by_user_id)
                VALUES (%s, %s, %s)
                RETURNING loan_id, loan_date, due_date, status;
                """,
                (member_id, book_id, issued_by_user_id),
            )
            new_loan = cur.fetchone()
            new_loan_id = new_loan["loan_id"]
            print(
                f"  New loan_id={new_loan_id}, loan_date={new_loan['loan_date']}, "
                f"due_date={new_loan['due_date']}, status={new_loan['status']}"
            )

            # 3) Check book availability AFTER INSERT
            cur.execute(
                """
                SELECT book_id, title, total_copies, available_copies
                FROM books
                WHERE book_id = %s;
                """,
                (book_id,),
            )
            after_insert = cur.fetchone()
            print(f"- Book AFTER INSERT:")
            print(
                f"  total_copies={after_insert['total_copies']}, "
                f"available_copies={after_insert['available_copies']}"
            )

            # 4) Mark that loan as Returned -> AFTER UPDATE trigger should +1 available_copies
            print("- Updating loan status to 'Returned' (should increase available_copies)...")
            cur.execute(
                """
                UPDATE loans
                SET status = 'Returned',
                    return_date = CURRENT_DATE
                WHERE loan_id = %s;
                """,
                (new_loan_id,),
            )

            # 5) Check book availability AFTER UPDATE
            cur.execute(
                """
                SELECT book_id, title, total_copies, available_copies
                FROM books
                WHERE book_id = %s;
                """,
                (book_id,),
            )
            after_update = cur.fetchone()
            print(f"- Book AFTER UPDATE to Returned:")
            print(
                f"  total_copies={after_update['total_copies']}, "
                f"available_copies={after_update['available_copies']}"
            )

        # Commit all changes
        conn.commit()

    print()


def test_views():
    print("=== 3) TESTING REPORTING VIEWS ===")

    with get_connection() as conn:
        with conn.cursor() as cur:
            # 1) active_loans_view
            print("- active_loans_view (first 5 rows)")
            cur.execute("SELECT * FROM active_loans_view ORDER BY due_date LIMIT 5;")
            rows = cur.fetchall()
            for r in rows:
                print(
                    f"  loan_id={r['loan_id']}, member={r['member_name']}, "
                    f"book={r['title']}, status={r['status']}"
                )
            print()

            # 2) overdue_loans_view
            print("- overdue_loans_view (first 5 rows)")
            cur.execute(
                "SELECT * FROM overdue_loans_view ORDER BY days_overdue DESC LIMIT 5;"
            )
            rows = cur.fetchall()
            for r in rows:
                print(
                    f"  loan_id={r['loan_id']}, member={r['member_name']}, "
                    f"book={r['title']}, days_overdue={r['days_overdue']}, "
                    f"fine_outstanding={r['fine_outstanding_amount']}"
                )
            print()

            # 3) member_borrowing_summary_view
            print("- member_borrowing_summary_view (first 5 rows)")
            cur.execute(
                """
                SELECT *
                FROM member_borrowing_summary_view
                ORDER BY total_loans DESC
                LIMIT 5;
                """
            )
            rows = cur.fetchall()
            for r in rows:
                print(
                    f"  member_id={r['member_id']}, "
                    f"name={r['first_name']} {r['last_name']}, "
                    f"total_loans={r['total_loans']}, "
                    f"fines_outstanding={r['total_fines_outstanding']}"
                )
            print()

            # 4) book_popularity_view
            print("- book_popularity_view (all books)")
            cur.execute(
                """
                SELECT *
                FROM book_popularity_view
                ORDER BY times_borrowed DESC;
                """
            )
            rows = cur.fetchall()
            for r in rows:
                print(
                    f"  book_id={r['book_id']}, title={r['title']}, "
                    f"times_borrowed={r['times_borrowed']}"
                )
            print()

            # 5) book_club_membership_view
            print("- book_club_membership_view (all book clubs)")
            cur.execute(
                """
                SELECT *
                FROM book_club_membership_view
                ORDER BY total_members DESC;
                """
            )
            rows = cur.fetchall()
            for r in rows:
                print(
                    f"  club_id={r['book_club_id']}, name={r['club_name']}, "
                    f"total_members={r['total_members']}"
                )

    print()


def main():
    print("====================================")
    print(" SMARTLIBRARY SQL SYSTEM SANITY TEST")
    print("====================================\n")

    test_functions()
    test_triggers()
    test_views()

    print("=== ALL SQL SYSTEM CHECKS COMPLETED ===")


if __name__ == "__main__":
    main()
