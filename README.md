# Course Change Impact Analyzer (Project 021)

An internal Python and SQLite utility for **Career Lab Consulting** that detects syllabus updates from JSON data, identifies affected students, generates student notifications, and produces a summary audit report.

## Project Structure

- `data/new_courses.json` — Incoming updated course syllabus data
- `db/course_impact.db` — SQLite database storing `courses`, `students`, and `change_logs`
- `src/init_db.py` — Initializes database schema
- `src/seed_data.py` — Seeds initial sample courses and student enrollments
- `src/nlp_diff.py` — Compares old and new course versions/topics
- `src/detect_changes.py` — Detects syllabus changes and logs them into `change_logs`
- `src/impact_analyzer.py` — Finds impacted students for changed courses
- `src/notifier.py` — Generates formatted notifications into `notifications_output.txt`
- `src/report.py` — Generates summary metrics and saves `summary_report.txt`
- `notifications_output.txt` — Generated student notifications output
- `summary_report.txt` — Generated summary report output

## Setup & Execution

Activate your virtual environment and run the pipeline from the project root (`course_change_impact_analyzer`):

```powershell
python -m src.detect_changes
python -m src.impact_analyzer
python -m src.notifier
python -m src.report