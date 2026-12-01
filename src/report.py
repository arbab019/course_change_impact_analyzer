import sqlite3
from pathlib import Path
from datetime import datetime

# Project root folder ka path nikalna (src -> course_change_impact_analyzer)
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db" / "course_impact.db"
NOTIFICATIONS_FILE = BASE_DIR / "notifications_output.txt"
REPORT_FILE = BASE_DIR / "summary_report.txt"


def generate_report():
    if not DB_PATH.exists():
        print(f"Error: Database not found at {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 1. Total courses aur syllabus change logs count karna
    cursor.execute("SELECT COUNT(*) FROM courses")
    total_courses = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM change_logs")
    total_change_logs = cursor.fetchone()[0]

    cursor.execute("SELECT DISTINCT course_id FROM change_logs")
    changed_courses = [row[0] for row in cursor.fetchall()]

    # 2. Unique impacted students count karna (join between change_logs and students)
    cursor.execute("""
        SELECT COUNT(DISTINCT s.student_id)
        FROM students s
        JOIN change_logs cl ON s.course_id = cl.course_id
    """)
    impacted_students_count = cursor.fetchone()[0]

    conn.close()

    # 3. Generated notifications count karna
    notifications_count = 0
    if NOTIFICATIONS_FILE.exists():
        content = NOTIFICATIONS_FILE.read_text(encoding="utf-8")
        notifications_count = content.count("=== Notification #")

    # 4. Clean summary report text banana
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    courses_list_str = ", ".join(changed_courses) if changed_courses else "None"

    report_lines = [
        "=" * 55,
        "COURSE CHANGE IMPACT ANALYZER - SUMMARY REPORT",
        "=" * 55,
        f"Generated At            : {timestamp}",
        f"Total Courses in DB     : {total_courses}",
        f"Total Change Logs       : {total_change_logs}",
        f"Changed Courses         : {len(changed_courses)} ({courses_list_str})",
        f"Unique Impacted Students: {impacted_students_count}",
        f"Notifications Generated : {notifications_count}",
        "=" * 55,
    ]

    report_text = "\n".join(report_lines)

    # Console par print karna aur file mein save karna
    print(report_text)
    REPORT_FILE.write_text(report_text, encoding="utf-8")
    print(f"\nReport saved successfully to: {REPORT_FILE}")


if __name__ == "__main__":
    generate_report()
