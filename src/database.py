import sqlite3
from config import DB_PATH

def log_violation(violation_type):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS violations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT
        )
    """)

    cursor.execute("INSERT INTO violations (type) VALUES (?)", (violation_type,))
    conn.commit()
    conn.close()