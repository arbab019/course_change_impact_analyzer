import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db" / "course_impact.db"


def main():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    courses_data = [
        ("CRS-101", "Python Programming", "v1.0", "Python basics, loops, functions"),
        ("CRS-102", "SQL & Database Basics", "v1.0", "SQLite, tables, queries, joins"),
        ("CRS-103", "Generative AI & RAG", "v1.0", "Prompts, embeddings, vector search"),
    ]

    cursor.executemany(
        """
        INSERT OR IGNORE INTO courses (course_id, course_name, current_version, last_updated)
        VALUES (?, ?, ?, ?)
        """,
        courses_data,
    )

    students_data = [
        ("STU-001", "Aarav Sharma", "aarav.sharma@example.com", "CRS-101", "Intro,Loops"),
        ("STU-002", "Priya Verma", "priya.verma@example.com", "CRS-101", "Intro"),
        ("STU-003", "Rohan Gupta", "rohan.gupta@example.com", "CRS-102", "Intro,Joins"),
        ("STU-004", "Neha Singh", "neha.singh@example.com", "CRS-103", "Intro,RAG"),
    ]

    cursor.executemany(
        """
        INSERT OR IGNORE INTO students (student_id, name, email, course_id, completed_modules)
        VALUES (?, ?, ?, ?, ?)
        """,
        students_data,
    )

    conn.commit()
    conn.close()
    print("Data seed ho gaya hai:", DB_PATH)


if __name__ == "__main__":
    main()
