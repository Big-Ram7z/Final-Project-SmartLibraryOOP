# gui/screens/login_screen.py

from __future__ import annotations

from pathlib import Path

from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QMessageBox,
    QFrame,
)

from backend.services.auth_service import AuthService


class LoginWindow(QWidget):
    """
    Clean white login screen.
    - Light grey background for the window
    - White card in the middle
    - White text boxes with dark text
    - White login button (no black bars)
    - Optional Limkokwing logo at the top (if the file exists)
    """

    login_success = pyqtSignal(object)

    def __init__(self, auth_service: AuthService, parent=None):
        super().__init__(parent)
        self.auth_service = auth_service
        self._setup_ui()

    # ---------- logo helper (optional) ----------

    def _get_logo_pixmap(self) -> QPixmap:
        
        try:
            root_dir = Path(__file__).resolve().parents[2]  # project root
            logo_path = root_dir / "gui" / "assets" / "images" / "limkokwing_logo.jpeg"
            return QPixmap(str(logo_path))
        except Exception:
            return QPixmap()

    # ---------- UI ----------

    def _setup_ui(self) -> None:
        self.setWindowTitle("SmartLibrary - Login")
        self.resize(600, 430)

        # Light overall background
        self.setStyleSheet("background-color: #F3F4F6;")

        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        center_layout = QVBoxLayout()
        center_layout.setContentsMargins(0, 0, 0, 0)
        center_layout.setSpacing(0)

        # ----- White card -----
        card = QFrame()
        card.setFrameShape(QFrame.StyledPanel)
        card.setMaximumWidth(420)
        card.setMinimumWidth(360)
        card.setStyleSheet(
            """
            QFrame {
                background-color: #FFFFFF;
                border-radius: 16px;
                border: 1px solid #E5E7EB;
            }
            """
        )

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(28, 28, 28, 28)
        card_layout.setSpacing(18)

        # ----- Logo (optional) -----
        logo_label = QLabel()
        logo_pix = self._get_logo_pixmap()
        if not logo_pix.isNull():
            logo_pix = logo_pix.scaledToWidth(220, Qt.SmoothTransformation)
            logo_label.setPixmap(logo_pix)
        logo_label.setAlignment(Qt.AlignCenter)

        # ----- Titles -----
        title = QLabel("SmartLibrary")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            "font-size: 18pt; font-weight: bold; color: #111827; letter-spacing: 1px;"
        )

        subtitle = QLabel("Limkokwing University of Creative Technology")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #6B7280; font-size: 9pt;")

        # ----- Form -----
        form_layout = QFormLayout()
        form_layout.setSpacing(12)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username (e.g. admin)")
        self.username_input.setStyleSheet(
            """
            QLineEdit {
                background-color: #FFFFFF;
                color: #111827;
                border: 1px solid #D1D5DB;
                border-radius: 4px;
                padding: 4px 6px;
            }
            QLineEdit:focus {
                border: 1px solid #FBBF24;
            }
            """
        )

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet(
            """
            QLineEdit {
                background-color: #FFFFFF;
                color: #111827;
                border: 1px solid #D1D5DB;
                border-radius: 4px;
                padding: 4px 6px;
            }
            QLineEdit:focus {
                border: 1px solid #FBBF24;
            }
            """
        )

        form_layout.addRow("Username", self.username_input)
        form_layout.addRow("Password", self.password_input)

        # Demo info
        self.info_label = QLabel(
            "Demo: username 'admin', password 'hashed_admin_pw'."
        )
        self.info_label.setAlignment(Qt.AlignLeft)
        self.info_label.setStyleSheet("color: #9CA3AF; font-size: 8pt;")

        # ----- White login button (no black) -----
        self.login_button = QPushButton("LOGIN")
        self.login_button.setFixedHeight(34)
        self.login_button.setStyleSheet(
            """
            QPushButton {
                background-color: #FFFFFF;
                border: 1px solid #D1D5DB;
                border-radius: 4px;
                padding: 6px 14px;
                color: #111827;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #F3F4F6;
            }
            """
        )
        self.login_button.clicked.connect(self._handle_login)

        # Small footer bits
        forgot_label = QLabel("Forgot password?")
        forgot_label.setAlignment(Qt.AlignCenter)
        forgot_label.setStyleSheet("color: #9CA3AF; font-size: 8pt;")

        footer = QLabel(
            "By logging in you agree to the SmartLibrary usage policy."
        )
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: #9CA3AF; font-size: 8pt;")

        # Assemble card
        card_layout.addWidget(logo_label)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(6)
        card_layout.addLayout(form_layout)
        card_layout.addWidget(self.info_label)
        card_layout.addWidget(self.login_button)
        card_layout.addWidget(forgot_label)
        card_layout.addSpacing(6)
        card_layout.addWidget(footer)

        center_layout.addStretch(1)
        center_layout.addWidget(card, alignment=Qt.AlignCenter)
        center_layout.addStretch(1)

        root_layout.addLayout(center_layout)

    # ---------- logic ----------

    def _handle_login(self) -> None:
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Login failed", "Please enter both fields.")
            return

        success, user, message = self.auth_service.login(username, password)

        if not success or user is None:
            QMessageBox.warning(self, "Login failed", message)
            return

        QMessageBox.information(self, "Login successful", message)
        self.login_success.emit(user)
