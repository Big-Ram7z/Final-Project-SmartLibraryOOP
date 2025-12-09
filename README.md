# SmartLibrary – Desktop Library Management System

SmartLibrary is a Python + PostgreSQL desktop application for managing a small academic library at **Limkokwing University of Creative Technology**.

It supports:

- Secure staff login
- Book catalog search
- Member management
- Book clubs
- Loan issuing, returning, and overdue tracking
- A dashboard with live statistics (total books, active loans, overdue loans)

---

## 1. Technology Stack

**Backend**
- Python 3.10+
- PostgreSQL 13+
- `psycopg2` – PostgreSQL driver
- Custom DAOs for `books`, `members`, `loans`, `book_clubs`, `users`, etc.

**GUI**

- `PyQt5` – desktop user interface toolkit
- Screens:
  - Login screen
  - Main window with tabs:
    - Dashboard
    - Book Catalog
    - Members
    - Book Clubs
    - Active Loans
    - Overdue Loans

---

## 2. Project Structure (high-level)

SmartLibrary/
│
├── database/
│   ├── migrations/
│   │   ├── _create_tables.sql(01-04)
│   │   ├── 002_insert_sample_data.sql
│   │   ├── 003_functions.sql
│   │   ├── 004_triggers.sql
│   │   
│   │
│   ├── erd/
│   │   └── ERD_Diagram.png
│   │
│   ├── queries/
│   │   ├── basic_queries.sql
│   │   ├── join_queries.sql
│   │   ├── reporting_views.sql
│   │   └── testing_queries.sql
│   │
│   └── connection.py
│
├── backend/
│   ├── models/
│   │   ├── book.py
│   │   ├── author.py
│   │   ├── member.py
│   │   ├── book_club.py
│   │   ├── loan.py
│   │   ├── user.py
│   │   └── role.py
│   │
│   ├── dao/
│   │   ├── book_dao.py
│   │   ├── author_dao.py
│   │   ├── member_dao.py
│   │   ├── loan_dao.py
│   │   ├── bookclub_dao.py
│   │   └── user_dao.py
│   │
│   ├── services/
│   │   ├── loan_service.py
│   │   └── auth_service.py
│   │
│    
│       
│      
│
├── gui/
│   ├── screens/
│   │   ├── login_screen.py
│   │   ├── main_window.py
│   │   
│   │   
│   │   
│   │
│   |
│   │   
│   │   
│   │   
│   │
│   ├── assets/
│   │   
│   │   
│   │   └── images/
│   │       ├──limkokwing_logo.jpeg
│   └── main.py
│
├── tests/
│   ├── test_models.py
│   ├── test_dao.py
│   ├── test_services.py
│   ├── test_sql_system.py
│   └── test_gui.py
│
├── docs/
│   ├── report/
│   │   ├── Requirements_Specification.pdf
│   │   ├── Technical_Report.pdf
│   │   └── Presentation_Slides.pptx
│   │
│   ├── uml/
│   │   ├── class_diagram.png
│   │   
│   ├── Media1.mp4  
│   │
│   └── mockups/
│       └── gui_wireframes.png
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md





3. Prerequisites

Before running SmartLibrary, install:

Python

Version: 3.10 or later

Check:
python --version

PostgreSQL

Version: 13 or later

Make sure psql works from the command line:
psql --version

4. Python Environment & Dependencies

It is recommended to use a virtual environment.
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
#   On Windows:
venv\Scripts\activate
#   On macOS / Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

psycopg2==2.9.6
PyQt5==5.15.7
python-dotenv>=0.21

5.1 Create Database & User

Log into PostgreSQL:
psql -U postgres
Inside psql:
CREATE DATABASE smartlibrary_db;

CREATE USER smartlibrary_user WITH PASSWORD 'your_strong_password';
GRANT ALL PRIVILEGES ON DATABASE smartlibrary_db TO smartlibrary_user;

Exit psql with \q.

5.2 Configure Connection Settings

In the project root, create a .env file (or adjust database/connection.py if it uses hard-coded values):
DB_NAME=smartlibrary_db
DB_USER=smartlibrary_user
DB_PASSWORD=your_strong_password
DB_HOST=localhost
DB_PORT=5432

Make sure database/connection.py reads these variables (for example, using os.environ or python-dotenv).

5.3 Run Migration Scripts

From the project root (with the virtualenv activated), run the SQL migration files using psql:
# 1. Core tables (roles, users, authors, books, members, book_clubs, book_club_members, loans, etc.)
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/001_core_tables.sql

# 2. Functions, triggers, and helper procedures (e.g., calculate_due_date, availability updates)
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/002_functions_and_triggers.sql

# 3. Views (active_loans_view, overdue_loans_view, dashboard summary views, etc.)
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/003_views.sql

# 4. Optional: sample data (seed roles, users, books, members, clubs, loans)
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/004_sample_data.sql

6. Running the GUI

From the project root (virtualenv still active):
python -m gui.main

This will:

Open the Login Screen (SmartLibrary + Limkokwing logo).

After successful login, open the Main Window with tabs:

Dashboard (live stats from database)

Book Catalog (searchable table of books)

Members (with search, loan history, and issue-loan button)

Book Clubs (list of clubs and their details)

Active Loans (list with “Return Selected Loan”)

Overdue Loans (list with days overdue and fine status)

6.1 Default Demo Login

If you loaded the sample data, use:

Username: admin

Password: hashed_admin_pw
(or whatever admin password you used in your sample data script)

7. Main Features (GUI Workflows)

These are the key flows you can demonstrate in your report / demo video:

7.1 Login

Staff user enters username and password.

System validates against users table and loads role information.

7.2 Book Search (Book Catalog tab)

Search box filters books by title.

Table shows ID, Title, Year, Available copies, Total copies, Shelf location.

Double-click a row to see full book details (dialog).

7.3 Member Management (Members tab)

Search by name or student ID.

Table shows student ID, name, faculty, programme, level, membership status, max loans.

Buttons:

View Loan History – opens dialog with all loans for the selected member.

Issue Loan – starts issuing a new book loan for the selected member.

7.4 Book Clubs (Book Clubs tab)

Grid of reading clubs: club name, genre/focus, day, time, frequency, meeting location, member count, status.

7.5 Loans

Active Loans tab – list of all non-returned loans from active_loans_view.

Columns: Loan ID, Member, Book, Loan Date, Due Date, Status, Member ID.

Button: Return Selected Loan updates loan status and book availability.

Overdue Loans tab – loans past due date from overdue_loans_view.

Shows days overdue, total fine, fine outstanding, and fine status.

7.6 Dashboard

Displays live counts:

Total Books

Active Loans

Overdue Loans

Values are read from database views (via StatsDAO).

8. “How to Run” – Quick Steps for the Marker

This is a short version of the steps above so the marker can quickly run the project.

Open a terminal in the project root folder.

Create and activate virtual environment

python -m venv venv
venv\Scripts\activate        # on Windows



Install Python dependencies

pip install -r requirements.txt


Prepare PostgreSQL

Create the database and user:

psql -U postgres


Inside psql:

CREATE DATABASE smartlibrary_db;
CREATE USER smartlibrary_user WITH PASSWORD 'your_strong_password';
GRANT ALL PRIVILEGES ON DATABASE smartlibrary_db TO smartlibrary_user;
\q


Configure connection

In the project root, create a file named .env:

DB_NAME=smartlibrary_db
DB_USER=smartlibrary_user
DB_PASSWORD=your_strong_password
DB_HOST=localhost
DB_PORT=5432


Run database scripts

psql -U smartlibrary_user -d smartlibrary_db -f database/sql/001_core_tables.sql
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/002_functions_and_triggers.sql
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/003_views.sql
psql -U smartlibrary_user -d smartlibrary_db -f database/sql/004_sample_data.sql


Launch the GUI

python -m gui.main


Log in

Use the demo credentials (from the sample data), for example:

Username: admin

Password: hashed_admin_pw

Test main flows

Dashboard → view summary stats

Book Catalog → search and open book details

Members → search, view loan history, issue loan

Book Clubs → list of clubs

Active Loans → select a loan and click Return Selected Loan

Overdue Loans → view days overdue and fines


9. Dependencies Summary

If you need to explicitly list them in the README for marking:

Python 3.10+
PostgreSQL 13+
psycopg2==2.9.6
PyQt5==5.15.7
python-dotenv>=0.21


(Plus any other support libraries you included in requirements.txt.)

10. Troubleshooting

Cannot connect to database

Check .env values.

Confirm the database and user exist in PostgreSQL.

Try connecting manually:

psql -U smartlibrary_user -d smartlibrary_db


Migrations fail with “relation already exists”

You may have run scripts previously. You can:

Drop and recreate the database, or

Comment out the already-created objects in the SQL.

GUI doesn’t launch / PyQt5 error

Confirm PyQt5 is installed inside the virtualenv:

pip show PyQt5

11. Credits

Project developed as part of the Database and OOP Final Project for Limkokwing University of Creative Technology.

SmartLibrary – making it easier to manage books, members, and reading culture on campus. 📚


