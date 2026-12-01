import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db" / "course_impact.db"


def get_impacted_students(db_path: Path = DB_PATH) -> list[dict]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    query = """
        SELECT
            s.student_id,
            s.name AS student_name,
            s.email,
            s.completed_modules,
            s.course_id,
            cl.old_version,
            cl.new_version,
            cl.change_summary,
            cl.impact_level,
            cl.detected_at
        FROM students s
        JOIN change_logs cl ON s.course_id = cl.course_id
        ORDER BY cl.detected_at DESC, s.student_id ASC
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


if __name__ == "__main__":
    impacted = get_impacted_students()
    print(f"Total impacted student records: {len(impacted)}")
    for item in impacted:
        print(
            f"- {item['student_name']} ({item['student_id']}) | "
            f"Course: {item['course_id']} | "
            f"Impact: {item['impact_level']} | "
            f"Change: {item['change_summary']}"
        )
