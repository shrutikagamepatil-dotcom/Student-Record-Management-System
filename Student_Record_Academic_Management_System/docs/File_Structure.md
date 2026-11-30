# File and Folder Organization

- `main.py` — application entry point.
- `src/student_system/` — modular application source code.
  - `cli.py` — user menu and input/output.
  - `manager.py` — student validation and CRUD operations.
  - `academic.py` — average, grade, attendance and report logic.
  - `storage.py` — JSON file persistence.
- `data/students.json` — live student records used by the application.
- `data/sample_students.json` — fictional sample data for demonstration.
- `reports/` — generated report cards.
- `docs/` — design, algorithms, pseudocode, flowcharts and testing documentation.
- `tests/` — automated unit tests.
- `screenshots/` — screenshots captured by the student during execution.
- `.vscode/launch.json` — optional VS Code run/debug configuration.
