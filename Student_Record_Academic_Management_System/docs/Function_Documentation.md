# Function Documentation

| Module | Function | Purpose |
|---|---|---|
| `manager.py` | `validate_marks(marks)` | Checks that marks are numeric and within 0–100. |
| `manager.py` | `validate_student(student)` | Validates required fields, subject/mark counts and attendance. |
| `manager.py` | `add_student(records, student)` | Adds a validated record if its roll number is unique. |
| `manager.py` | `search_student(records, roll_no)` | Returns a matching record or `None`. |
| `manager.py` | `update_student(records, roll_no, updates)` | Updates permitted record fields after validation. |
| `manager.py` | `delete_student(records, roll_no)` | Removes a matching record or raises `LookupError`. |
| `manager.py` | `class_average(records)` | Calculates the mean of student averages. |
| `manager.py` | `sorted_students(records)` | Returns records sorted by student name. |
| `manager.py` | `report_for_student(records, roll_no)` | Creates a report for the requested student. |
| `academic.py` | `calculate_average(marks)` | Returns mean marks; raises `ValueError` for empty input. |
| `academic.py` | `calculate_grade(average)` | Returns a grade using the project grade scale. |
| `academic.py` | `attendance_percentage(attended, total)` | Calculates attendance safely. |
| `academic.py` | `generate_report(student)` | Formats the report card text. |
| `storage.py` | `load_data(file_path)` | Loads JSON records or initializes a missing file. |
| `storage.py` | `save_data(records, file_path)` | Saves records to JSON. |
| `cli.py` | `run()` | Runs the interactive menu and connects the modules. |

## Built-in functions used
- `sum()` — adds marks.
- `len()` — counts marks and records.
- `sorted()` — sorts the student list.
- `zip()` — pairs subject names with marks.
- `next()` — finds the first matching student.
- `enumerate()` — used where indexed iteration is useful (for example, subject-entry numbering).
