# Course Change Impact Analyzer

An internal Python and SQLite utility that detects syllabus updates from JSON files, analyzes student impact across courses, generates notifications, and compiles summary reports.

## Project Structure

```text
course_change_impact_analyzer/
├── data/
│   └── new_courses.json
├── db/
│   └── course_impact.db
├── src/
│   ├── detect_changes.py
│   ├── impact_analyzer.py
│   ├── init_db.py
│   ├── inspect_db.py
│   ├── nlp_diff.py
│   ├── notifier.py
│   ├── report.py
│   └── seed_data.py
├── notifications_output.txt
├── summary_report.txt
└── README.md

Run the scripts in order from the repository root directory:

python src/init_db.py
python src/seed_data.py
python src/inspect_db.py
python src/detect_changes.py
python src/impact_analyzer.py
python src/notifier.py
python src/report.py
