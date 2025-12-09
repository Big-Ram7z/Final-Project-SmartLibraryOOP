# gui/screens/main_window.py

from __future__ import annotations

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QFormLayout,
    QLineEdit,
    QComboBox,
    QSpinBox,
    QLabel,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QPushButton,
    QDialog,
    QDialogButtonBox,
    QMessageBox,      
    QInputDialog,
)

from backend.models.user import User
from backend.models.book import Book
from backend.dao.book_dao import BookDAO
from backend.dao.stats_dao import StatsDAO
from backend.dao.loan_dao import LoanDAO   # LoanDAO for Active + Overdue Loans
from backend.dao.member_dao import MemberDAO
from backend.models.member import Member
from backend.dao.bookclub_dao import BookClubDAO
from backend.models.loan import Loan



# ==========================
# Dashboard Tab
# ==========================

class DashboardTab(QWidget):
    """
    Dashboard tab with a welcome message and summary cards.
    Numbers are loaded from the database via StatsDAO.
    """

    def __init__(self, user: User, stats_dao: StatsDAO, parent=None):
        super().__init__(parent)
        self.user = user
        self.stats_dao = stats_dao
        self._setup_ui()

    def _create_card(self, title: str, value: str, description: str) -> QFrame:
        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 10px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(4)

        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("font-size: 10pt; color: #6B7280;")

        lbl_value = QLabel(value)
        lbl_value.setStyleSheet(
            "font-size: 22pt; font-weight: bold; color: #111827;"
        )

        lbl_desc = QLabel(description)
        lbl_desc.setStyleSheet("color: #9CA3AF; font-size: 9pt;")

        layout.addWidget(lbl_title)
        layout.addWidget(lbl_value)
        layout.addWidget(lbl_desc)

        return card

    def _setup_ui(self) -> None:
        outer = QVBoxLayout()
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)

        # White card that sits on the dark main background
        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        title = QLabel(
            f"Welcome, {self.user.username} "
            f"({self.user.role.name if self.user.role else 'User'})"
        )
        title.setStyleSheet("font-size: 18pt; font-weight: bold; color: #111827;")

        subtitle = QLabel(
            "SmartLibrary dashboard overview. "
            "These figures are calculated from the live database."
        )
        subtitle.setStyleSheet("color: #6B7280; font-size: 10pt;")
        subtitle.setWordWrap(True)

        # --- fetch stats from DB ---
        stats = self.stats_dao.get_dashboard_stats()
        total_books_value = str(stats["total_books"])
        active_loans_value = str(stats["active_loans"])
        overdue_loans_value = str(stats["overdue_loans"])

        # Row of summary cards
        cards_row = QHBoxLayout()
        cards_row.setSpacing(12)

        card_total_books = self._create_card(
            "Total Books",
            total_books_value,
            "Books currently catalogued in SmartLibrary.",
        )
        card_active_loans = self._create_card(
            "Active Loans",
            active_loans_value,
            "Borrowed books not yet returned.",
        )
        card_overdue = self._create_card(
            "Overdue Loans",
            overdue_loans_value,
            "Loans with overdue status.",
        )

        cards_row.addWidget(card_total_books)
        cards_row.addWidget(card_active_loans)
        cards_row.addWidget(card_overdue)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addLayout(cards_row)
        layout.addStretch(1)

        outer.addWidget(card)
        self.setLayout(outer)


# ==========================
# Book Detail Dialog
# ==========================

class BookDetailDialog(QDialog):
    """
    Simple, read-only popup showing details of one book.
    Uses the fields you populate in get_book_by_id:
      book_id, title, publication_year, total_copies, available_copies,
      shelf_location, call_number, language, is_reference_only
    """

    def __init__(self, book: Book, parent=None):
        super().__init__(parent)
        self.book = book
        self._setup_ui()

    def _setup_ui(self) -> None:
        self.setWindowTitle(f"Book Details - {self.book.title}")
        self.resize(430, 320)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        title = QLabel(self.book.title or "")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #111827;")
        layout.addWidget(title)

        # Helper for simple lines
        def line(label: str, value: str) -> QLabel:
            lbl = QLabel(f"<b>{label}:</b> {value}")
            lbl.setTextFormat(Qt.RichText)
            lbl.setStyleSheet("font-size: 10pt;")
            return lbl

        layout.addWidget(line("Book ID", str(self.book.book_id)))
        layout.addWidget(line("Year", str(self.book.publication_year or "—")))
        layout.addWidget(line("Language", self.book.language or "—"))

        copies_text = (
            f"{self.book.available_copies or 0} available / "
            f"{self.book.total_copies or 0} total"
        )
        layout.addWidget(line("Copies", copies_text))

        layout.addWidget(line("Shelf", self.book.shelf_location or "—"))
        layout.addWidget(line("Call number", self.book.call_number or "—"))

        ref_text = "Yes" if getattr(self.book, "is_reference_only", False) else "No"
        layout.addWidget(line("Reference only", ref_text))

        layout.addStretch(1)

class MemberDetailDialog(QDialog):
    """
    Simple read-only popup showing details for one member.
    """

    def __init__(self, member: Member, parent=None):
        super().__init__(parent)
        self.member = member
        self._setup_ui()

    def _setup_ui(self) -> None:
        self.setWindowTitle(
            f"Member Details - {self.member.first_name} {self.member.last_name}"
        )
        self.resize(420, 320)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        title = QLabel(f"{self.member.first_name} {self.member.last_name}")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #111827;")
        layout.addWidget(title)

        def line(label: str, value: str) -> QLabel:
            lbl = QLabel(f"<b>{label}:</b> {value}")
            lbl.setTextFormat(Qt.RichText)
            lbl.setStyleSheet("font-size: 10pt;")
            return lbl

        layout.addWidget(line("Member ID", str(self.member.member_id)))
        layout.addWidget(line("Student ID", self.member.student_id or "—"))
        layout.addWidget(line("Email", self.member.email or "—"))
        layout.addWidget(line("Phone", self.member.phone_number or "—"))
        layout.addWidget(line("Faculty", self.member.faculty or "—"))
        layout.addWidget(line("Department", self.member.department or "—"))
        layout.addWidget(line("Programme", self.member.programme or "—"))
        layout.addWidget(line("Level", self.member.level_of_study or "—"))
        layout.addWidget(line("Status", self.member.membership_status or "—"))
        layout.addWidget(
            line(
                "Max loans",
                str(self.member.max_allowed_loans if self.member.max_allowed_loans else 0),
            )
        )
        layout.addWidget(line("Address", self.member.address or "—"))

        layout.addStretch(1)

# ==========================
# Book Club Members Dialog
# ==========================

class ClubMembersDialog(QDialog):
    """
    Shows the list of members for a specific book club.
    """

    def __init__(self, club_row: dict, club_dao: BookClubDAO, parent=None):
        super().__init__(parent)
        self.club_row = club_row
        self.club_dao = club_dao
        self._setup_ui()

    def _setup_ui(self) -> None:
        club_name = self.club_row["club_name"]
        club_code = self.club_row["book_club_id"]

        self.setWindowTitle(f"Members of {club_name} (ID {club_code})")
        self.resize(650, 400)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        title = QLabel(f"Members of {club_name}")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #111827;")

        subtitle = QLabel("All members currently registered to this book club.")
        subtitle.setStyleSheet("color: #6B7280; font-size: 10pt;")
        subtitle.setWordWrap(True)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["Member ID", "Student ID", "Name", "Joined", "Admin", "Status"]
        )
        self.table.setSortingEnabled(True)
        self.table.setAlternatingRowColors(True)

        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.table)
        layout.addWidget(self.result_label)

        # Load data
        self._load_members()

    def _load_members(self) -> None:
        club_id = self.club_row["book_club_id"]
        members = self.club_dao.get_members_for_club(club_id)

        self.table.setRowCount(len(members))

        for row, m in enumerate(members):
            self.table.setItem(row, 0, QTableWidgetItem(str(m["member_id"])))
            self.table.setItem(row, 1, QTableWidgetItem(m["student_id"] or ""))
            self.table.setItem(row, 2, QTableWidgetItem(m["full_name"] or ""))
            self.table.setItem(row, 3, QTableWidgetItem(str(m["joined_at"] or "")))
            self.table.setItem(
                row,
                4,
                QTableWidgetItem("Yes" if m["is_club_admin"] else "No"),
            )
            self.table.setItem(
                row, 5, QTableWidgetItem(m["membership_status"] or "")
            )

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(members)} member(s) found")




# ==========================
# Book Catalog Tab
# ==========================

class BookCatalogTab(QWidget):
    """
    Book catalog tab with search and a table of books.
    Uses BookDAO to load data from PostgreSQL.
    """

    def __init__(self, book_dao: BookDAO, parent=None):
        super().__init__(parent)
        self.book_dao = book_dao
        self._setup_ui()
        self._load_all_books()

    def _setup_ui(self) -> None:
        outer = QVBoxLayout()
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)

        # White card on dark background
        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Book Catalog")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; color: #111827;")

        # Search row
        search_row = QHBoxLayout()
        search_row.setSpacing(8)

        lbl_search = QLabel("Search by title:")
        lbl_search.setStyleSheet("color: #6B7280; font-size: 10pt;")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Type part of a title...")

        btn_search = QPushButton("Search")
        btn_reset = QPushButton("Reset")

        btn_search.clicked.connect(self._handle_search)
        btn_reset.clicked.connect(self._handle_reset)

        search_row.addWidget(lbl_search)
        search_row.addWidget(self.search_input)
        search_row.addWidget(btn_search)
        search_row.addWidget(btn_reset)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Title", "Year", "Available", "Total", "Shelf"]
        )
        self.table.setSortingEnabled(True)
        self.table.setAlternatingRowColors(True)

        # open details on double-click
        self.table.cellDoubleClicked.connect(self._open_book_details)

        # Result label
        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addLayout(search_row)
        layout.addWidget(self.table)
        layout.addWidget(self.result_label)

        outer.addWidget(card)
        self.setLayout(outer)

    def _populate_table(self, books: list[Book]) -> None:
        self.table.setRowCount(len(books))

        for row, book in enumerate(books):
            self.table.setItem(row, 0, QTableWidgetItem(str(book.book_id)))
            self.table.setItem(row, 1, QTableWidgetItem(book.title or ""))
            self.table.setItem(
                row, 2, QTableWidgetItem(str(book.publication_year or ""))
            )
            self.table.setItem(
                row, 3, QTableWidgetItem(str(book.available_copies or 0))
            )
            self.table.setItem(
                row, 4, QTableWidgetItem(str(book.total_copies or 0))
            )
            self.table.setItem(
                row, 5, QTableWidgetItem(book.shelf_location or "")
            )

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(books)} book(s) found")

    def _load_all_books(self) -> None:
        books = self.book_dao.get_all_books()
        self._populate_table(books)

    def _handle_search(self) -> None:
        term = self.search_input.text().strip()
        if not term:
            self._load_all_books()
            return

        books = self.book_dao.find_books_by_title(term)
        self._populate_table(books)

    def _handle_reset(self) -> None:
        self.search_input.clear()
        self._load_all_books()

    def _open_book_details(self, row: int, column: int) -> None:
        """
        When a user double-clicks any cell in a row, open
        the BookDetailDialog for that book.
        """
        id_item = self.table.item(row, 0)
        if not id_item:
            return

        try:
            book_id = int(id_item.text())
        except ValueError:
            return

        book = self.book_dao.get_book_by_id(book_id)
        if book is None:
            return

        dlg = BookDetailDialog(book, self)
        dlg.exec_()


# inside gui/screens/main_window.py

class MemberLoansDialog(QDialog):
    """
    Shows the full loan history for one member.
    We pass in a list[Loan] that was already loaded by LoanDAO.
    """

    def __init__(self, member: Member, loans: list[Loan], parent=None):
        super().__init__(parent)
        self.member = member
        self.loans = loans  # <-- store the list directly
        self._setup_ui()
        self._populate_table()

    def _setup_ui(self) -> None:
        self.setWindowTitle(
            f"Loan History - {self.member.first_name} {self.member.last_name} "
            f"({self.member.student_id})"
        )
        self.resize(700, 350)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        title = QLabel(
            f"Loan history for {self.member.first_name} {self.member.last_name} "
            f"({self.member.student_id})"
        )
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #111827;")

        subtitle = QLabel("All loans issued to this member.")
        subtitle.setStyleSheet("color: #6B7280; font-size: 9pt;")

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(
            [
                "Loan ID",
                "Book",
                "Loan Date",
                "Due Date",
                "Return Date",
                "Status",
                "Fine Outstanding",
            ]
        )
        self.table.setAlternatingRowColors(True)
        self.table.setSortingEnabled(True)

        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.table)
        layout.addWidget(self.result_label)

    def _populate_table(self) -> None:
        loans = self.loans or []
        self.table.setRowCount(len(loans))

        for row, loan in enumerate(loans):
            self.table.setItem(row, 0, QTableWidgetItem(str(loan.loan_id)))
            self.table.setItem(row, 1, QTableWidgetItem(loan.book.title or ""))
            self.table.setItem(row, 2, QTableWidgetItem(str(loan.loan_date or "")))
            self.table.setItem(row, 3, QTableWidgetItem(str(loan.due_date or "")))
            self.table.setItem(row, 4, QTableWidgetItem(str(loan.return_date or "")))
            self.table.setItem(row, 5, QTableWidgetItem(loan.status or ""))
            self.table.setItem(
                row,
                6,
                QTableWidgetItem(str(loan.fine_outstanding_amount or 0)),
            )

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(loans)} loan(s) found")

class MemberFormDialog(QDialog):
    """
    Simple dialog to add or edit a Member.
    If member is None -> create mode.
    If member is provided -> edit mode.
    """

    def __init__(self, parent=None, member: Member | None = None):
        super().__init__(parent)
        self.member = member
        self._setup_ui()
        if self.member is not None:
            self._populate_from_member()

    def _setup_ui(self) -> None:
        self.setWindowTitle("Member Details")
        self.resize(400, 320)

        layout = QVBoxLayout(self)

        form = QFormLayout()
        form.setLabelAlignment(Qt.AlignRight)

        self.student_id_input = QLineEdit()
        self.first_name_input = QLineEdit()
        self.last_name_input = QLineEdit()
        self.email_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.faculty_input = QLineEdit()
        self.department_input = QLineEdit()
        self.programme_input = QLineEdit()
        self.level_input = QLineEdit()

        self.status_input = QComboBox()
        self.status_input.addItems(["Active", "Suspended", "Expired", "Inactive"])

        self.max_loans_input = QSpinBox()
        self.max_loans_input.setRange(0, 20)
        self.max_loans_input.setValue(3)

        form.addRow("Student ID:", self.student_id_input)
        form.addRow("First name:", self.first_name_input)
        form.addRow("Last name:", self.last_name_input)
        form.addRow("Email:", self.email_input)
        form.addRow("Phone:", self.phone_input)
        form.addRow("Faculty:", self.faculty_input)
        form.addRow("Department:", self.department_input)
        form.addRow("Programme:", self.programme_input)
        form.addRow("Level of study:", self.level_input)
        form.addRow("Status:", self.status_input)
        form.addRow("Max allowed loans:", self.max_loans_input)

        layout.addLayout(form)

        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel, parent=self
        )
        buttons.accepted.connect(self._on_accept)
        buttons.rejected.connect(self.reject)

        layout.addWidget(buttons)

    def _populate_from_member(self) -> None:
        """Fill the form fields from the existing Member."""
        self.student_id_input.setText(self.member.student_id or "")
        self.first_name_input.setText(self.member.first_name or "")
        self.last_name_input.setText(self.member.last_name or "")
        self.email_input.setText(self.member.email or "")
        self.phone_input.setText(self.member.phone_number or "")

        self.faculty_input.setText(self.member.faculty or "")
        self.department_input.setText(self.member.department or "")
        self.programme_input.setText(self.member.programme or "")
        self.level_input.setText(self.member.level_of_study or "")

        # status
        idx = self.status_input.findText(self.member.membership_status or "Active")
        if idx >= 0:
            self.status_input.setCurrentIndex(idx)

        # max loans
        if self.member.max_allowed_loans is not None:
            self.max_loans_input.setValue(self.member.max_allowed_loans)

    def _on_accept(self) -> None:
        # Basic validation
        if not self.student_id_input.text().strip():
            QMessageBox.warning(self, "Missing data", "Student ID is required.")
            return
        if not self.first_name_input.text().strip():
            QMessageBox.warning(self, "Missing data", "First name is required.")
            return
        if not self.last_name_input.text().strip():
            QMessageBox.warning(self, "Missing data", "Last name is required.")
            return
        if not self.email_input.text().strip():
            QMessageBox.warning(self, "Missing data", "Email is required.")
            return

        self.accept()

    # Helper to build a Member object from the form
    def build_member(self, existing_member: Member | None = None) -> Member:
        if existing_member is not None:
            member_id = existing_member.member_id
        else:
            member_id = None

        return Member(
            member_id=member_id,
            student_id=self.student_id_input.text().strip(),
            first_name=self.first_name_input.text().strip(),
            last_name=self.last_name_input.text().strip(),
            email=self.email_input.text().strip(),
            phone_number=self.phone_input.text().strip() or None,
            faculty=self.faculty_input.text().strip() or None,
            department=self.department_input.text().strip() or None,
            programme=self.programme_input.text().strip() or None,
            level_of_study=self.level_input.text().strip() or None,
            membership_status=self.status_input.currentText(),
            max_allowed_loans=int(self.max_loans_input.value()),
            address=None,
        )


# ==========================
# Members Tab
# ==========================

class MembersTab(QWidget):
    """
    Members tab:
      - Shows list of members
      - Search by name or student ID
      - Double-click a row OR click 'View Loan History' → Loan history dialog
      - 'Issue Loan' → create a new loan for the selected member
      - NEW: Add / Edit / Deactivate member (CRUD)
    """

    def __init__(self, member_dao: MemberDAO, loan_dao: LoanDAO, current_user: User, parent=None):
        super().__init__(parent)
        self.member_dao = member_dao
        self.loan_dao = loan_dao
        self.current_user = current_user  # logged-in staff user

        self._setup_ui()
        self._load_members()

    # ---------- UI setup ----------

    def _setup_ui(self) -> None:
        outer = QVBoxLayout()
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)

        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Members")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; color: #111827;")

        # --- Search row ---
        search_row = QHBoxLayout()
        search_row.setSpacing(8)

        lbl_search = QLabel("Search by name or student ID:")
        lbl_search.setStyleSheet("color: #6B7280; font-size: 10pt;")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Type a name or student ID...")

        btn_search = QPushButton("Search")
        btn_reset = QPushButton("Reset")

        btn_search.clicked.connect(self._handle_search)
        btn_reset.clicked.connect(self._handle_reset)

        search_row.addWidget(lbl_search)
        search_row.addWidget(self.search_input)
        search_row.addWidget(btn_search)
        search_row.addWidget(btn_reset)

        # --- Table ---
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Student ID",
                "Name",
                "Faculty",
                "Programme",
                "Level",
                "Status",
                "Max loans",
            ]
        )
        self.table.setSortingEnabled(True)
        self.table.setAlternatingRowColors(True)

        # Double-click → open loan history dialog
        self.table.cellDoubleClicked.connect(self._open_member_loans)

        # --- Buttons row (bottom) ---
        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(8)

        # CRUD buttons (left)
        self.btn_add_member = QPushButton("Add Member")
        self.btn_edit_member = QPushButton("Edit Member")
        self.btn_deactivate_member = QPushButton("Deactivate Member")

        self.btn_add_member.clicked.connect(self._on_add_member)
        self.btn_edit_member.clicked.connect(self._on_edit_member)
        self.btn_deactivate_member.clicked.connect(self._on_deactivate_member)

        buttons_row.addWidget(self.btn_add_member)
        buttons_row.addWidget(self.btn_edit_member)
        buttons_row.addWidget(self.btn_deactivate_member)

        buttons_row.addStretch(1)

        # Existing actions (right)
        self.btn_view_loans = QPushButton("View Loan History")
        self.btn_issue_loan = QPushButton("Issue Loan")

        self.btn_view_loans.clicked.connect(self._handle_view_loans)
        self.btn_issue_loan.clicked.connect(self._handle_issue_loan)

        buttons_row.addWidget(self.btn_view_loans)
        buttons_row.addWidget(self.btn_issue_loan)

        # --- Result label ---
        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addLayout(search_row)
        layout.addWidget(self.table)
        layout.addLayout(buttons_row)
        layout.addWidget(self.result_label)

        outer.addWidget(card)
        self.setLayout(outer)

    # ---------- Data helpers ----------

    def _load_members(self) -> None:
        members = self.member_dao.get_all_members()
        self._populate_table(members)

    def _populate_table(self, members) -> None:
        self.table.setRowCount(len(members))

        for row, m in enumerate(members):
            name = f"{m.first_name} {m.last_name}"

            self.table.setItem(row, 0, QTableWidgetItem(str(m.member_id)))
            self.table.setItem(row, 1, QTableWidgetItem(m.student_id or ""))
            self.table.setItem(row, 2, QTableWidgetItem(name))
            self.table.setItem(row, 3, QTableWidgetItem(m.faculty or ""))
            self.table.setItem(row, 4, QTableWidgetItem(m.programme or ""))
            self.table.setItem(row, 5, QTableWidgetItem(m.level_of_study or ""))
            self.table.setItem(row, 6, QTableWidgetItem(m.membership_status or ""))
            self.table.setItem(row, 7, QTableWidgetItem(str(m.max_allowed_loans or 0)))

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(members)} member(s) found")

    # ---------- Search ----------

    def _handle_search(self) -> None:
        term = self.search_input.text().strip().lower()
        if not term:
            self._load_members()
            return

        all_members = self.member_dao.get_all_members()
        filtered = []
        for m in all_members:
            name = f"{m.first_name} {m.last_name}".lower()
            if term in name or term in (m.student_id or "").lower():
                filtered.append(m)

        self._populate_table(filtered)

    def _handle_reset(self) -> None:
        self.search_input.clear()
        self._load_members()

    # ---------- Selection helpers ----------

    def _get_selected_member_id_and_name(self):
        """Return (member_id, display_name) for the currently selected row, or (None, None)."""
        row = self.table.currentRow()
        if row < 0:
            return None, None

        id_item = self.table.item(row, 0)
        name_item = self.table.item(row, 2)
        if not id_item:
            return None, None

        try:
            member_id = int(id_item.text())
        except ValueError:
            return None, None

        display_name = name_item.text() if name_item else f"Member #{member_id}"
        return member_id, display_name

    def _get_selected_member_id(self) -> int | None:
        """Helper to get member_id from the currently selected row."""
        current_row = self.table.currentRow()
        if current_row < 0:
            return None

        id_item = self.table.item(current_row, 0)  # column 0 = member_id
        if not id_item:
            return None

        try:
            return int(id_item.text())
        except ValueError:
            return None

    # ---------- View loan history ----------

    def _open_member_loans(self, row: int, column: int) -> None:
        id_item = self.table.item(row, 0)
        if not id_item:
            return
        try:
            member_id = int(id_item.text())
        except ValueError:
            return

        member = self.member_dao.get_member_by_id(member_id)
        if member is None:
            return

        loans = self.loan_dao.get_loans_by_member(member_id)

        # Make sure MemberLoansDialog is imported or defined somewhere
        dlg = MemberLoansDialog(member, loans, self)
        dlg.exec_()

    def _handle_view_loans(self) -> None:
        """
        Button handler: uses the currently selected row to open the loan history.
        """
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.information(
                self, "No member selected", "Please select a member first."
            )
            return

        self._open_member_loans(row, 0)

    # ---------- Issue new loan ----------

    def _handle_issue_loan(self) -> None:
        """
        Button handler: issue a new loan for the selected member.
          1) Ensure a member is selected
          2) Ask for Book ID
          3) Call LoanDAO.create_loan(...)
          4) Show success / error
        """
        member_id, display_name = self._get_selected_member_id_and_name()
        if member_id is None:
            QMessageBox.information(
                self, "No member selected", "Please select a member first."
            )
            return

        # Ask for a Book ID
        book_id, ok = QInputDialog.getInt(
            self,
            "Issue Loan",
            f"Issue a loan to {display_name}.\n\nEnter Book ID:",
            min=1,
        )
        if not ok:
            return  # user cancelled

        try:
            new_loan_id = self.loan_dao.create_loan(
                member_id=member_id,
                book_id=book_id,
                issued_by_user_id=self.current_user.user_id,
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Could not issue loan",
                f"An error occurred while issuing the loan:\n\n{e}",
            )
            return

        QMessageBox.information(
            self,
            "Loan created",
            f"Loan #{new_loan_id} issued successfully to {display_name} "
            f"for book ID {book_id}.",
        )

    # ---------- CRUD: Add / Edit / Deactivate ----------

    def _on_add_member(self) -> None:
        dialog = MemberFormDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            new_member = dialog.build_member(existing_member=None)
            new_id = self.member_dao.create_member(new_member)

            QMessageBox.information(
                self,
                "Member created",
                f"New member created with ID {new_id}.",
            )
            # Reload the table to show the new member
            self._load_members()

    def _on_edit_member(self) -> None:
        member_id = self._get_selected_member_id()
        if member_id is None:
            QMessageBox.warning(
                self,
                "No selection",
                "Please select a member row to edit.",
            )
            return

        existing = self.member_dao.get_member_by_id(member_id)
        if existing is None:
            QMessageBox.warning(
                self,
                "Not found",
                "The selected member no longer exists in the database.",
            )
            return

        dialog = MemberFormDialog(self, member=existing)
        if dialog.exec_() == QDialog.Accepted:
            updated_member = dialog.build_member(existing_member=existing)
            self.member_dao.update_member(updated_member)

            QMessageBox.information(
                self,
                "Member updated",
                "Member details have been updated.",
            )
            self._load_members()

    def _on_deactivate_member(self) -> None:
        member_id = self._get_selected_member_id()
        if member_id is None:
            QMessageBox.warning(
                self,
                "No selection",
                "Please select a member row to deactivate.",
            )
            return

        reply = QMessageBox.question(
            self,
            "Confirm deactivation",
            "Are you sure you want to mark this member as Inactive?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            return

        self.member_dao.deactivate_member(member_id)

        QMessageBox.information(
            self,
            "Member deactivated",
            "The member has been marked as Inactive.",
        )
        self._load_members()



# ==========================
# Book Clubs Tab
# ==========================

class BookClubsTab(QWidget):
    """
    Lists all book clubs with size and meeting info.
    Double-click a row to see its members.
    """

    def __init__(self, club_dao: BookClubDAO, parent=None):
        super().__init__(parent)
        self.club_dao = club_dao
        self._clubs: list[dict] = []  # keep current rows in memory

        self._setup_ui()
        self._load_clubs()

    def _setup_ui(self) -> None:
        outer = QVBoxLayout()
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)

        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Book Clubs")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; color: #111827;")

        # Search row
        search_row = QHBoxLayout()
        search_row.setSpacing(8)

        lbl_search = QLabel("Search by club name:")
        lbl_search.setStyleSheet("color: #6B7280; font-size: 10pt;")

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Type part of a club name...")

        btn_search = QPushButton("Search")
        btn_reset = QPushButton("Reset")

        btn_search.clicked.connect(self._handle_search)
        btn_reset.clicked.connect(self._handle_reset)

        search_row.addWidget(lbl_search)
        search_row.addWidget(self.search_input)
        search_row.addWidget(btn_search)
        search_row.addWidget(btn_reset)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Club Name",
                "Genre / Focus",
                "Day",
                "Time",
                "Frequency",
                "Location",
                "Members",
                "Status",
            ]
        )
        self.table.setSortingEnabled(True)
        self.table.setAlternatingRowColors(True)

        # Double-click => open members dialog
        self.table.cellDoubleClicked.connect(self._open_members_dialog)

        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addLayout(search_row)
        layout.addWidget(self.table)
        layout.addWidget(self.result_label)

        outer.addWidget(card)
        self.setLayout(outer)

    # ---------- Data helpers ----------

    def _load_clubs(self) -> None:
        clubs = self.club_dao.get_book_clubs()
        self._populate_table(clubs)

    def _populate_table(self, clubs: list[dict]) -> None:
        self._clubs = clubs
        self.table.setRowCount(len(clubs))

        for row, c in enumerate(clubs):
            self.table.setItem(row, 0, QTableWidgetItem(str(c["book_club_id"])))
            self.table.setItem(row, 1, QTableWidgetItem(c["club_name"] or ""))
            self.table.setItem(row, 2, QTableWidgetItem(c["focus_genre"] or ""))
            self.table.setItem(row, 3, QTableWidgetItem(c["meeting_day"] or ""))
            self.table.setItem(row, 4, QTableWidgetItem(str(c["meeting_time"] or "")))
            self.table.setItem(
                row, 5, QTableWidgetItem(c["meeting_frequency"] or "")
            )
            self.table.setItem(row, 6, QTableWidgetItem(c["meeting_location"] or ""))
            self.table.setItem(
                row, 7, QTableWidgetItem(str(c["total_members"] or 0))
            )
            self.table.setItem(row, 8, QTableWidgetItem(c["club_status"] or ""))

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(clubs)} book club(s) found")

    # ---------- Search / reset ----------

    def _handle_search(self) -> None:
        term = self.search_input.text().strip()
        if not term:
            self._load_clubs()
            return

        clubs = self.club_dao.search_book_clubs(term)
        self._populate_table(clubs)

    def _handle_reset(self) -> None:
        self.search_input.clear()
        self._load_clubs()

    # ---------- Members dialog ----------

    def _open_members_dialog(self, row: int, column: int) -> None:
        if row < 0 or row >= len(self._clubs):
            return

        club_row = self._clubs[row]
        dlg = ClubMembersDialog(club_row, self.club_dao, self)
        dlg.exec_()




# ==========================
# Active Loans Tab
# ==========================

class ActiveLoansTab(QWidget):
    """
    Shows all active (Borrowed) loans using active_loans_view.
    Allows staff to mark a selected loan as Returned.
    """

    def __init__(self, loan_dao: LoanDAO, current_user: User, parent=None):
        super().__init__(parent)
        self.loan_dao = loan_dao
        self.current_user = current_user  # logged-in user doing the return

        self._setup_ui()
        self._load_loans()

    def _setup_ui(self) -> None:
        outer = QVBoxLayout()
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)

        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Active Loans")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; color: #111827;")

        subtitle = QLabel("List of all books currently borrowed by members.")
        subtitle.setStyleSheet("color: #6B7280; font-size: 10pt;")
        subtitle.setWordWrap(True)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(
            ["Loan ID", "Member", "Book", "Loan Date", "Due Date", "Status", "Member ID"]
        )
        self.table.setSortingEnabled(True)
        self.table.setAlternatingRowColors(True)

        # Bottom buttons row
        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(8)
        buttons_row.addStretch(1)

        self.btn_return = QPushButton("Return Selected Loan")
        self.btn_return.clicked.connect(self._handle_return_loan)

        buttons_row.addWidget(self.btn_return)

        # Result label
        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.table)
        layout.addLayout(buttons_row)
        layout.addWidget(self.result_label)

        outer.addWidget(card)
        self.setLayout(outer)

    # ---------- Data helpers ----------

    def _load_loans(self) -> None:
        loans = self.loan_dao.get_active_loans()
        self._populate_table(loans)

    def _populate_table(self, loans) -> None:
        self.table.setRowCount(len(loans))

        for row, loan in enumerate(loans):
            # loan is a DictRow from active_loans_view
            self.table.setItem(row, 0, QTableWidgetItem(str(loan["loan_id"])))
            self.table.setItem(row, 1, QTableWidgetItem(loan["member_name"]))
            self.table.setItem(row, 2, QTableWidgetItem(loan["title"]))
            self.table.setItem(row, 3, QTableWidgetItem(str(loan["loan_date"])))
            self.table.setItem(row, 4, QTableWidgetItem(str(loan["due_date"])))
            self.table.setItem(row, 5, QTableWidgetItem(loan["status"]))
            self.table.setItem(row, 6, QTableWidgetItem(str(loan["member_id"])))

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(loans)} active loan(s) found")

    # ---------- Selection helper ----------

    def _get_selected_loan_id_and_title(self):
        row = self.table.currentRow()
        if row < 0:
            return None, None

        id_item = self.table.item(row, 0)
        title_item = self.table.item(row, 2)

        if not id_item:
            return None, None

        try:
            loan_id = int(id_item.text())
        except ValueError:
            return None, None

        book_title = title_item.text() if title_item else f"Loan #{loan_id}"
        return loan_id, book_title

    # ---------- Return loan ----------

    def _handle_return_loan(self) -> None:
        loan_id, book_title = self._get_selected_loan_id_and_title()
        if loan_id is None:
            QMessageBox.information(
                self,
                "No loan selected",
                "Please select a loan in the table first.",
            )
            return

        # Ask for confirmation
        reply = QMessageBox.question(
            self,
            "Confirm return",
            f"Mark loan #{loan_id} for '{book_title}' as returned?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if reply != QMessageBox.Yes:
            return

        try:
            self.loan_dao.mark_loan_returned(
                loan_id=loan_id,
                received_by_user_id=self.current_user.user_id,
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error returning book",
                f"Could not mark the loan as returned:\n\n{e}",
            )
            return

        QMessageBox.information(
            self,
            "Book returned",
            f"Loan #{loan_id} has been marked as Returned.",
        )

        # Reload the active loans list – this loan should disappear
        self._load_loans()



# ==========================
# Overdue Loans Tab
# ==========================

class OverdueLoansTab(QWidget):
    """
    Shows all overdue loans using the overdue_loans_view.
    """

    def __init__(self, loan_dao: LoanDAO, parent=None):
        super().__init__(parent)
        self.loan_dao = loan_dao
        self._setup_ui()
        self._load_overdue_loans()

    def _setup_ui(self) -> None:
        outer = QVBoxLayout()
        outer.setContentsMargins(16, 16, 16, 16)
        outer.setSpacing(12)

        card = QFrame()
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 14px;
                border: 1px solid #E5E7EB;
            }
            """
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("Overdue Loans")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; color: #111827;")

        subtitle = QLabel(
            "Loans whose due dates have passed, including fines and days overdue."
        )
        subtitle.setStyleSheet("color: #6B7280; font-size: 10pt;")
        subtitle.setWordWrap(True)

        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(
            [
                "Loan ID",
                "Member",
                "Book",
                "Due Date",
                "Days Overdue",
                "Fine (Total)",
                "Fine Outstanding",
                "Status",
            ]
        )
        self.table.setSortingEnabled(True)
        self.table.setAlternatingRowColors(True)

        self.result_label = QLabel("")
        self.result_label.setStyleSheet("color: #6B7280; font-size: 9pt;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.table)
        layout.addWidget(self.result_label)

        outer.addWidget(card)
        self.setLayout(outer)

    def _load_overdue_loans(self) -> None:
        rows = self.loan_dao.get_overdue_loans()
        self.table.setRowCount(len(rows))

        for row_index, row in enumerate(rows):
            self.table.setItem(row_index, 0, QTableWidgetItem(str(row["loan_id"])))
            self.table.setItem(row_index, 1, QTableWidgetItem(row["member_name"]))
            self.table.setItem(row_index, 2, QTableWidgetItem(row["title"]))
            self.table.setItem(row_index, 3, QTableWidgetItem(str(row["due_date"])))
            self.table.setItem(row_index, 4, QTableWidgetItem(str(row["days_overdue"])))
            self.table.setItem(row_index, 5, QTableWidgetItem(str(row["fine_amount"])))
            self.table.setItem(
                row_index, 6, QTableWidgetItem(str(row["fine_outstanding_amount"]))
            )
            self.table.setItem(row_index, 7, QTableWidgetItem(row["fine_status"]))

        self.table.resizeColumnsToContents()
        self.result_label.setText(f"{len(rows)} overdue loan(s) found")


# ==========================
# Main Window
# ==========================

class MainWindow(QMainWindow):
    """
    Main SmartLibrary window with:
      - Limkokwing-style header (black + gold)
      - Dashboard tab
      - Book Catalog tab
      - Active Loans tab
      - Overdue Loans tab
    """

    def __init__(self, user: User, parent=None):
        super().__init__(parent)
        self.user = user
        self.book_dao = BookDAO()
        self.stats_dao = StatsDAO()
        self.loan_dao = LoanDAO()
        self.member_dao = MemberDAO()
        self.bookclub_dao = BookClubDAO()


        self.setWindowTitle("SmartLibrary")
        self.resize(1100, 700)

        self._setup_ui()

    def _setup_ui(self) -> None:
        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # --- Header bar (black + gold) ---
        header = QFrame()
        header.setStyleSheet(
            """
            QFrame {
                background-color: #000000;
            }
            """
        )
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(16, 8, 16, 8)
        header_layout.setSpacing(8)

        app_label = QLabel("SmartLibrary")
        app_label.setStyleSheet(
            "color: #FBBF24; font-size: 18pt; font-weight: bold;"
        )

        user_label = QLabel(f"Logged in as {self.user.username}")
        user_label.setStyleSheet(
            "color: #E5E7EB; font-size: 10pt;"
        )

        header_layout.addWidget(app_label)
        header_layout.addStretch(1)
        header_layout.addWidget(user_label, alignment=Qt.AlignRight)

        # --- Tabs ---
        tabs = QTabWidget()
        tabs.addTab(DashboardTab(self.user, self.stats_dao), "Dashboard")
        tabs.addTab(BookCatalogTab(self.book_dao), "Book Catalog")
        tabs.addTab(MembersTab(self.member_dao, self.loan_dao, self.user), "Members")
        tabs.addTab(BookClubsTab(self.bookclub_dao), "Book Clubs")
        tabs.addTab(ActiveLoansTab(self.loan_dao, self.user), "Active Loans")
        tabs.addTab(OverdueLoansTab(self.loan_dao), "Overdue Loans")  

        root.addWidget(header)
        root.addWidget(tabs)

        self.setCentralWidget(central)
