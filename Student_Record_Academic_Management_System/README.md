# Student Record and Academic Management System

**Version:** 1.0.0  
**Language:** Python 3  
**Storage:** JSON file (persistent local storage)

## 1. Project overview
This project implements a modular Student Record and Academic Management System. It can register, search, update and delete student records; calculate academic averages and grades; calculate attendance; save records permanently; reload records; and generate report cards.

It follows the assignment workflow:

**Problem Understanding → Algorithm Design → Flowchart → Pseudocode → Modular Design → Python Implementation → Testing → Documentation**

## 2. Features
- Add a student with roll number, name, class/division, subject marks and attendance.
- Search by roll number.
- Update a student's name or class/division.
- Delete a student after confirmation.
- Calculate an average for each student and the class.
- Generate a text report card in `reports/`.
- Save and load records using `data/students.json`.
- Validate marks, attendance and duplicate roll numbers.
- Handle missing records, invalid input, missing files and invalid JSON gracefully.

## 3. Requirements
- Python 3.9 or later recommended.
- Visual Studio Code (recommended) with the Microsoft Python extension.
- No external Python packages are required.

## 4. Run in VS Code
1. Extract the ZIP file.
2. Open VS Code.
3. Select **File → Open Folder** and select the extracted `Student_Record_Academic_Management_System` folder.
4. Open **Terminal → New Terminal**.
5. Check Python: `python --version` (on some Windows systems use `py --version`).
6. Run: `python main.py` (or `py main.py`).
7. Use the numbered menu. Choose `0` to save and exit.

The application creates `data/students.json` automatically if it does not exist. Records are saved after add/update/delete and again on exit.

## 5. Use sample data (optional)
The project includes `data/sample_students.json`. To try the sample records:
1. Close the application.
2. Make a backup of `data/students.json`.
3. Copy the contents of `data/sample_students.json` into `data/students.json`.
4. Run `python main.py`.

The sample names and marks are fictional demonstration data.

## 6. Run tests
From the project root, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover academic calculations, student CRUD operations, duplicate and missing records, and JSON file storage.

## 7. Project structure

```text
Student_Record_Academic_Management_System/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── .vscode/
│   └── launch.json
├── src/
│   └── student_system/
│       ├── __init__.py
│       ├── academic.py
│       ├── cli.py
│       ├── manager.py
│       └── storage.py
├── data/
│   ├── students.json
│   └── sample_students.json
├── reports/
├── docs/
│   ├── Functional_Design_Document.md
│   ├── Algorithm_Design_Report.md
│   ├── Pseudocode_Collection.md
│   ├── Function_Documentation.md
│   ├── Exception_Handling_Report.md
│   ├── File_Structure.md
│   ├── algorithms/
│   ├── flowcharts/
│   └── testing/
├── tests/
│   └── test_system.py
└── screenshots/
```

## 8. GitHub: create a repository from this ZIP
GitHub does not turn a ZIP into a repository automatically. First extract the ZIP, then upload the project folder contents or push the folder with Git.

### Option A — easiest: GitHub website
1. Sign in to [GitHub](https://github.com/).
2. Click **New repository**.
3. Repository name: `student-record-academic-management-system`.
4. Choose **Public** if your instructor needs to view it, or **Private** if you want restricted access.
5. Select **Add a README file** only if you are creating an empty repository without one. This ZIP already contains a README, so for the simplest upload leave GitHub's README, `.gitignore` and license options unchecked.
6. Create the repository.
7. Open the new repository and choose **Add file → Upload files**.
8. Extract the ZIP on your computer. Drag the *contents inside* the extracted project folder into the upload area (not the ZIP itself).
9. Wait for upload, enter a commit message such as `Add Student Management System project`, and click **Commit changes**.

### Option B — recommended: VS Code terminal with Git
Install Git if it is not already installed: [https://git-scm.com/downloads](https://git-scm.com/downloads). Open the extracted project folder in VS Code, then run:

```bash
git init
git add .
git commit -m "Initial commit: Student Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-record-academic-management-system.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use the repository URL shown by GitHub. GitHub may ask you to sign in or authorize Git Credential Manager. Never share your password or access token.

## 9. Before submission
- Run the program and test add, search, update, delete, report and restart/persistence.
- Run the automated tests.
- Add your own screenshots to `screenshots/` (the folder is intentionally empty until you capture your program).
- Update the student/college details in your submission document if required by your instructor.
- Push the final project to GitHub and paste the repository URL in your submission.

## 10. Scope and notes
This is a console-based academic project, not a production student information system. It stores data locally in JSON and does not include login roles, a database server, cloud synchronization or a graphical interface.
