from pathlib import Path

from src.impact_analyzer import get_impacted_students

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "notifications_output.txt"


def build_notification(item: dict) -> str:
    """Ek impacted student record ke liye notification text banata hai."""
    return (
        f"To: {item['student_name']} <{item['email']}> ({item['student_id']})\n"
        f"Course: {item['course_id']} | Impact: {item['impact_level']}\n"
        f"Change: {item['change_summary']}\n"
        f"Message: Hi {item['student_name']}, your course {item['course_id']} syllabus was updated. "
        f"Please check the new topics and version details."
    )


def generate_notifications() -> list[str]:
    """Sabhi impacted students ke liye notifications taiyar karta hai."""
    impacted = get_impacted_students()
    return [build_notification(item) for item in impacted]


def save_notifications(notices: list[str], output_path: Path = OUTPUT_FILE) -> Path:
    """Generated notifications ko ek text file mein save karta hai."""
    content = "\n\n".join(
        f"=== Notification #{idx} ===\n{note}"
        for idx, note in enumerate(notices, start=1)
    )
    output_path.write_text(content, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    notices = generate_notifications()
    saved_path = save_notifications(notices)

    high_impact_count = sum(
        1 for item in get_impacted_students() if item["impact_level"] == "HIGH"
    )

    print(f"Total notifications generated: {len(notices)}")
    print(f"HIGH impact alerts: {high_impact_count}")
    print(f"Saved report to: {saved_path}\n")

    for idx, notice in enumerate(notices, start=1):
        print(f"--- Notification #{idx} ---")
        print(notice)
        print()
