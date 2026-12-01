import json
import sqlite3
from datetime import datetime
from pathlib import Path
from src.nlp_diff import compare_topics

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db" / "course_impact.db"
NEW_COURSES_PATH = BASE_DIR / "data" / "new_courses.json"


def determine_impact(old_version: str, new_version: str, old_topics: str, new_topics: str) -> tuple[str, str]:
    old_major = old_version.lstrip("vV").split(".")[0]
    new_major = new_version.lstrip("vV").split(".")[0]

    reasons = []
    if old_version != new_version:
        reasons.append(f"Version changed from {old_version} to {new_version}")
    if old_topics != new_topics:
        reasons.append(f"Topics updated: '{old_topics}' -> '{new_topics}'")
        diff = compare_topics(old_topics, new_topics)
        if diff["added"]:
            reasons.append(f"Added: {', '.join(diff['added'])}")
        if diff["removed"]:
            reasons.append(f"Removed: {', '.join(diff['removed'])}")
        if diff["modified"]:
            reasons.append(f"Modified: {', '.join(diff['modified'])}")

    summary = "; ".join(reasons)

    if old_major != new_major:
        impact = "HIGH"
    elif old_topics != new_topics:
        impact = "MEDIUM"
    else:
        impact = "LOW"

    return impact, summary


def main() -> None:
    if not NEW_COURSES_PATH.exists():
        print(f"File nahi mili: {NEW_COURSES_PATH}")
        return

    with open(NEW_COURSES_PATH, "r", encoding="utf-8") as f:
        new_courses = json.load(f)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    detected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    changes_count = 0

    for course in new_courses:
        course_id = course["course_id"]
        new_version = course["version"]
        new_topics = course["topics"]

        cursor.execute(
            "SELECT current_version, last_updated FROM courses WHERE course_id = ?",
            (course_id,),
        )
        row = cursor.fetchone()

        if row is None:
            print(f"{course_id}: Database mein pehle se nahi mila, skip kiya gaya.")
            continue

        old_version, old_topics = row[0], row[1]

        if old_version == new_version and old_topics == new_topics:
            print(f"{course_id}: Koi badlav nahi mila.")
            continue

        impact_level, change_summary = determine_impact(
            old_version, new_version, old_topics, new_topics
        )

        cursor.execute(
            """
            INSERT INTO change_logs (
                course_id, old_version, new_version, change_summary, impact_level, detected_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (course_id, old_version, new_version, change_summary, impact_level, detected_at),
        )

        cursor.execute(
            """
            UPDATE courses
            SET current_version = ?, last_updated = ?
            WHERE course_id = ?
            """,
            (new_version, new_topics, course_id),
        )

        changes_count += 1
        print(f"{course_id}: [{impact_level}] {change_summary}")

    conn.commit()
    conn.close()
    print(f"\nTotal changes logged: {changes_count}")


if __name__ == "__main__":
    main()
