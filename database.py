
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "students.db"

def create_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            cgpa REAL NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM students")

    if cursor.fetchone()[0] == 0:
        students = [
            (1, "Aarav Sharma", "CSE", 8.7),
            (2, "Riya Verma", "ECE", 9.1),
            (3, "Kabir Singh", "CSE", 7.8),
            (4, "Ananya Gupta", "IT", 8.9),
            (5, "Ishaan Mehta", "CSE", 9.3),
            (6, "Meera Kapoor", "ECE", 7.5),
            (7, "Arjun Malhotra", "IT", 8.2),
            (8, "Sanya Jain", "CSE", 9.5),
            (9, "Dev Patel", "ME", 7.9),
            (10, "Tara Khanna", "CSE", 8.4)
        ]

        cursor.executemany(
            "INSERT INTO students VALUES (?, ?, ?, ?)",
            students
        )

    conn.commit()
    conn.close()
    print(f"Database created successfully: {DB_PATH}")



import pandas as pd
from sql_validator import validate_sql


def execute_query(query):
    is_valid, message = validate_sql(query)

    if not is_valid:
        raise ValueError(message)

    database_uri = f"file:{DB_PATH.resolve().as_posix()}?mode=ro"

    conn = sqlite3.connect(database_uri, uri=True)

    try:
        conn.execute("PRAGMA query_only = ON")
        result = pd.read_sql_query(query, conn)
        return result
    finally:
        conn.close()

if __name__ == "__main__":
    create_database()
