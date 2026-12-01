import sqlite3
from pathlib import Path

# Is file (src/init_db.py) se ek level upar jaakar project root nikalna
BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "db"
DB_PATH = DB_DIR / "course_impact.db"


def init_database():
    DB_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 1. Courses table (course ki details aur version track karne ke liye)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        course_id TEXT PRIMARY KEY,
        course_name TEXT NOT NULL,
        current_version TEXT NOT NULL,
        last_updated TEXT
    )
    """)

    # 2. Students table (enrolled students aur unki current progress)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        course_id TEXT NOT NULL,
        completed_modules TEXT,
        FOREIGN KEY (course_id) REFERENCES courses (course_id)
    )
    """)

    # 3. Change logs table (syllabus changes aur generated notices save karne ke liye)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS change_logs (
        log_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id TEXT NOT NULL,
        old_version TEXT,
        new_version TEXT,
        change_summary TEXT,
        impact_level TEXT,
        detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (course_id) REFERENCES courses (course_id)
    )
    """)

    conn.commit()
    conn.close()
    print(f"Database successfully initialized at: {DB_PATH}")


if __name__ == "__main__":
    init_database()
