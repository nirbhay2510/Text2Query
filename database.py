
import sqlite3
import pandas as pd

from pathlib import Path
from sql_validator import validate_sql


DB_PATH = Path(__file__).parent / "data" / "students.db"


def create_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("PRAGMA foreign_keys = ON")

    # 1. Departments Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            department_id INTEGER PRIMARY KEY,
            department_name TEXT NOT NULL UNIQUE,
            hod TEXT NOT NULL
        )
    """)

    # 2. Students Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            department_id INTEGER NOT NULL,
            admission_year INTEGER NOT NULL,
            cgpa REAL NOT NULL CHECK(cgpa BETWEEN 0 AND 10),

            FOREIGN KEY (department_id)
                REFERENCES departments(department_id)
        )
    """)

    # 3. Courses Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY,
            course_name TEXT NOT NULL,
            credits INTEGER NOT NULL CHECK(credits BETWEEN 1 AND 6),
            department_id INTEGER NOT NULL,

            FOREIGN KEY (department_id)
                REFERENCES departments(department_id),

            UNIQUE(course_name, department_id)
        )
    """)

    # 4. Enrollments Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enrollments (
            enrollment_id INTEGER PRIMARY KEY,
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            semester TEXT NOT NULL,
            academic_year INTEGER NOT NULL,
            grade TEXT NOT NULL,

            FOREIGN KEY (student_id)
                REFERENCES students(student_id),

            FOREIGN KEY (course_id)
                REFERENCES courses(course_id),

            UNIQUE(student_id, course_id, semester, academic_year)
        )
    """)

    # Indexes for faster searching and joins
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_students_department
        ON students(department_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_courses_department
        ON courses(department_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_enrollments_student
        ON enrollments(student_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_enrollments_course
        ON enrollments(course_id)
    """)

    # Insert sample data only when initializing a fresh database
    cursor.execute("SELECT COUNT(*) FROM departments")

    if cursor.fetchone()[0] == 0:

        # Departments
        departments = [
            (1, "Computer Science", "Dr. Sharma"),
            (2, "Electronics", "Dr. Verma"),
            (3, "Information Technology", "Dr. Gupta"),
            (4, "Mechanical Engineering", "Dr. Mehta")
        ]

        cursor.executemany("""
            INSERT INTO departments
            VALUES (?, ?, ?)
        """, departments)

        # Students
        students = [
            (1, "Aarav Sharma", "aarav@university.edu", 1, 2024, 8.7),
            (2, "Riya Verma", "riya@university.edu", 2, 2024, 9.1),
            (3, "Kabir Singh", "kabir@university.edu", 1, 2023, 7.8),
            (4, "Ananya Gupta", "ananya@university.edu", 3, 2024, 8.9),
            (5, "Ishaan Mehta", "ishaan@university.edu", 1, 2023, 9.3),
            (6, "Meera Kapoor", "meera@university.edu", 2, 2023, 7.5),
            (7, "Arjun Malhotra", "arjun@university.edu", 3, 2024, 8.2),
            (8, "Sanya Jain", "sanya@university.edu", 1, 2024, 9.5),
            (9, "Dev Patel", "dev@university.edu", 4, 2023, 7.9),
            (10, "Tara Khanna", "tara@university.edu", 1, 2024, 8.4)
        ]

        cursor.executemany("""
            INSERT INTO students
            VALUES (?, ?, ?, ?, ?, ?)
        """, students)

        # Courses
        courses = [
            (101, "Data Structures", 4, 1),
            (102, "Database Management Systems", 4, 1),
            (103, "Machine Learning", 3, 1),
            (104, "Digital Electronics", 4, 2),
            (105, "Web Development", 3, 3),
            (106, "Thermodynamics", 4, 4)
        ]

        cursor.executemany("""
            INSERT INTO courses
            VALUES (?, ?, ?, ?)
        """, courses)

        # Enrollments
        enrollments = [
            (1, 1, 101, "Odd", 2025, "A"),
            (2, 1, 102, "Odd", 2025, "A"),
            (3, 1, 103, "Even", 2025, "B"),
            (4, 2, 104, "Odd", 2025, "A"),
            (5, 3, 101, "Odd", 2025, "B"),
            (6, 3, 102, "Odd", 2025, "B"),
            (7, 4, 105, "Odd", 2025, "A"),
            (8, 5, 101, "Odd", 2025, "A"),
            (9, 5, 102, "Odd", 2025, "A"),
            (10, 5, 103, "Even", 2025, "A"),
            (11, 6, 104, "Odd", 2025, "B"),
            (12, 7, 105, "Odd", 2025, "A"),
            (13, 8, 101, "Odd", 2025, "A"),
            (14, 8, 102, "Odd", 2025, "A"),
            (15, 8, 103, "Even", 2025, "A"),
            (16, 9, 106, "Odd", 2025, "B"),
            (17, 10, 101, "Odd", 2025, "B"),
            (18, 10, 102, "Odd", 2025, "A"),
            (19, 2, 101, "Even", 2025, "A"),
            (20, 4, 103, "Even", 2025, "B")
        ]

        cursor.executemany("""
            INSERT INTO enrollments
            VALUES (?, ?, ?, ?, ?, ?)
        """, enrollments)

    conn.commit()
    conn.close()

    print("Advanced database created successfully!")
    print(f"Database location: {DB_PATH}")


def execute_query(query):

    # Validate SQL before execution
    is_valid, message = validate_sql(query)

    if not is_valid:
        raise ValueError(message)

    database_uri = (
        f"file:{DB_PATH.resolve().as_posix()}?mode=ro"
    )

    conn = sqlite3.connect(database_uri, uri=True)

    try:
        conn.execute("PRAGMA query_only = ON")
        conn.execute("PRAGMA foreign_keys = ON")

        result = pd.read_sql_query(query, conn)

        return result

    finally:
        conn.close()


def get_database_statistics():

    database_uri = (
        f"file:{DB_PATH.resolve().as_posix()}?mode=ro"
    )

    conn = sqlite3.connect(database_uri, uri=True)

    try:
        tables = [
            "departments",
            "students",
            "courses",
            "enrollments"
        ]

        statistics = {}

        for table in tables:
            result = conn.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()

            statistics[table] = result[0]

        return statistics

    finally:
        conn.close()


if __name__ == "__main__":

    create_database()

    print("\nDatabase Statistics:")

    for table, count in get_database_statistics().items():
        print(f"{table}: {count} records")
