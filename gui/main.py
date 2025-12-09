# gui/main.py

import sys
from pathlib import Path
import warnings

from PyQt5.QtWidgets import QApplication

# Hide the annoying sip deprecation warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

# --- Make sure we can import backend.* ----
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.services.auth_service import AuthService
from gui.screens.login_screen import LoginWindow
from gui.screens.main_window import MainWindow


# ---------- GLOBAL APP STYLE ----------
APP_STYLE = """
QMainWindow {
    background-color: #111827;
}

/* Tabs */
QTabWidget::pane {
    border: none;
}
QTabBar::tab {
    padding: 10px 24px;        /* more space */
    margin-right: 4px;
    background: transparent;
    color: #F9FAFB;
    font-weight: 500;
    min-width: 130px;          
    text-align: center;
}
QTabBar::tab:selected {
    color: #FBBF24;
    border-bottom: 3px solid #FBBF24;
}


/* Labels */
QLabel {
    color: #111827;
    font-size: 11pt;
}

/* Line edits */
QLineEdit {
    background-color: #FFFFFF;
    border: 1px solid #D1D5DB;
    border-radius: 4px;
    padding: 4px 6px;
}
QLineEdit:focus {
    border: 1px solid #FBBF24;
}

/* Buttons */
QPushButton {
    background-color: #FBBF24;   /* gold */
    border-radius: 4px;
    padding: 6px 14px;
    color: #111827;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #D97706;   /* darker gold */
}
QPushButton:disabled {
    background-color: #6B7280;
    color: #E5E7EB;
}

/* Table headers */
QHeaderView::section {
    background-color: #111827;
    color: #F9FAFB;
    padding: 4px;
    border: none;
    border-bottom: 1px solid #374151;
}

/* Table */
QTableWidget {
    background-color: #FFFFFF;
    gridline-color: #E5E7EB;
}
QTableWidget::item:selected {
    background-color: #FBBF24;
    color: #111827;
}
"""



def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_STYLE)

    auth_service = AuthService()

    # Keep refs so windows are not garbage-collected
    windows = {}

    login_window = LoginWindow(auth_service)
    windows["login"] = login_window

    def on_login_success(user):
        main_window = MainWindow(user)
        windows["main"] = main_window
        main_window.show()
        login_window.close()

    login_window.login_success.connect(on_login_success)
    login_window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
