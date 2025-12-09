# database/connection.py

import os
import psycopg2
from psycopg2.extras import DictCursor
from dotenv import load_dotenv

# Load variables from .env file in the project root
load_dotenv()

DB_NAME = os.getenv("DB_NAME", "SmartLibrary")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")


def get_connection():
    """
    Create and return a new PostgreSQL connection.

    Uses environment variables from .env:
    DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
    """
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        cursor_factory=DictCursor,  # lets us do row["column_name"]
    )
    return conn


def test_connection():
    """
    Simple helper to test the DB connection.

    Prints the PostgreSQL version and closes the connection.
    Run this manually during setup.
    """
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version_row = cur.fetchone()
        print("✅ Connected to PostgreSQL:")
        print(version_row[0])

        cur.close()
        conn.close()
        print("✅ Connection closed cleanly.")

    except Exception as e:
        print("❌ Error connecting to PostgreSQL:")
        print(e)
