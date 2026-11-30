# Functional Design Document

## 1. Purpose
To provide a modular Python application for managing student records and academic information with persistent file storage and graceful error handling.

## 2. Users
A student, teacher or administrator operating the program locally through its command-line menu.

## 3. Functional requirements
| ID | Requirement | Expected result |
|---|---|---|
| FR-01 | Add student | A valid unique roll number and student details are stored. |
| FR-02 | Search student | A matching record is displayed, or a not-found message appears. |
| FR-03 | Update student | Name or class/division is changed and saved. |
| FR-04 | Delete student | The selected record is removed after confirmation. |
| FR-05 | Calculate average | Subject marks are averaged. |
| FR-06 | Generate grade | Average is converted to a grade. |
| FR-07 | Attendance | Attendance percentage is calculated. |
| FR-08 | Generate report | A report card is displayed and written to `reports/`. |
| FR-09 | Save/load | Records persist in `data/students.json`. |
| FR-10 | Handle errors | Invalid values and missing records do not crash the menu. |

## 4. Input rules
- Roll number, student name and class/division must not be blank.
- Roll numbers must be unique.
- Each subject must have one corresponding mark.
- Marks must be numeric values from 0 to 100 inclusive.
- Attendance values must be whole numbers satisfying `0 <= attended <= total`.
- A student must have at least one subject mark.

## 5. Grade scale
| Average | Grade |
|---:|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 40–49.99 | E |
| Below 40 | F |

## 6. Data design
Each student is represented as a JSON object with `roll_no`, `name`, `class_name`, `subjects`, `marks`, `attendance_attended` and `attendance_total`. The JSON file contains a list of these objects.

## 7. Non-functional requirements
- Modular functions separate academic calculations, record operations, storage and user interaction.
- Data is stored locally in a readable JSON format.
- The program uses Python's standard library only.
- Errors are reported in understandable language.
- Unit tests can be run independently of the interactive menu.

## 8. Limitations
The program is a local console application. It does not provide authentication, multi-user concurrency, cloud backups or database-level access control.
