
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "tickets.db"


def create_table():
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL,
            category TEXT,
            sentiment TEXT,
            urgency TEXT,
            response TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_ticket(message, category, sentiment, urgency, response):
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tickets
        (message, category, sentiment, urgency, response)
        VALUES (?, ?, ?, ?, ?)
    """, (message, category, sentiment, urgency, response))

    connection.commit()
    connection.close()


def get_tickets():
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tickets ORDER BY id DESC")

    records = cursor.fetchall()

    connection.close()

    return records
