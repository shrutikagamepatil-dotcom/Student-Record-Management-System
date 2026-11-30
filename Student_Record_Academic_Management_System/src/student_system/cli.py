"""Command-line interface for the Student Record Management System."""
from .academic import generate_report
from .manager import (
    add_student, class_average, delete_student, report_for_student,
    search_student, sorted_students, update_student,
)
from .storage import load_data, save_data


def read_number(prompt, minimum=0, maximum=100):
    while True:
        try:
            value = float(input(prompt))
            if not minimum <= value <= maximum:
                raise ValueError
            return value
        except ValueError:
            print(f"Please enter a number from {minimum} to {maximum}.")


def read_student():
    roll_no = input("Roll number: ").strip()
    name = input("Student name: ").strip()
    class_name = input("Class/Division: ").strip()
    while True:
        try:
            count = int(input("Number of subjects: "))
            if count <= 0:
                raise ValueError
            break
        except ValueError:
            print("Enter a positive whole number.")
    subjects, marks = [], []
    for index in range(count):
        subject = input(f"Subject {index + 1} name: ").strip()
        while not subject:
            print("Subject name cannot be blank.")
            subject = input(f"Subject {index + 1} name: ").strip()
        subjects.append(subject)
        marks.append(read_number(f"Marks in {subject} (0-100): "))
    attended = read_number("Classes attended: ", 0, 100000)
    total = read_number("Total classes held: ", 0, 100000)
    while attended > total:
        print("Attended classes cannot exceed total classes.")
        attended = read_number("Classes attended: ", 0, 100000)
        total = read_number("Total classes held: ", 0, 100000)
    return {
        "roll_no": roll_no, "name": name, "class_name": class_name,
        "subjects": subjects, "marks": marks,
        "attendance_attended": int(attended), "attendance_total": int(total),
    }


def show_student(student):
    print(
        f"Roll: {student['roll_no']} | Name: {student['name']} | "
        f"Class: {student['class_name']} | Average: "
        f"{sum(student['marks']) / len(student['marks']):.2f}%"
    )


def run():
    records = load_data()
    menu = """
========== STUDENT MANAGEMENT SYSTEM ==========
1. Add student
2. Search student
3. Update student
4. Delete student
5. Calculate class average
6. Generate student report card
7. List all students
8. Save records
9. Reload records from file
0. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                student = add_student(records, read_student())
                save_data(records)
                print(f"Student {student['name']} added and saved.")
            elif choice == "2":
                student = search_student(records, input("Roll number: "))
                if student:
                    show_student(student)
                else:
                    print("Student record not found.")
            elif choice == "3":
                roll = input("Roll number to update: ").strip()
                student = search_student(records, roll)
                if not student:
                    print("Student record not found.")
                    continue
                print("1. Name  2. Class/Division")
                field = input("Select field: ").strip()
                if field == "1":
                    updates = {"name": input("New name: ").strip()}
                elif field == "2":
                    updates = {"class_name": input("New class/division: ").strip()}
                else:
                    print("Invalid update choice.")
                    continue
                update_student(records, roll, updates)
                save_data(records)
                print("Record updated and saved.")
            elif choice == "4":
                roll = input("Roll number to delete: ").strip()
                confirm = input("Delete this record? (y/n): ").strip().lower()
                if confirm == "y":
                    delete_student(records, roll)
                    save_data(records)
                    print("Record deleted.")
                else:
                    print("Delete cancelled.")
            elif choice == "5":
                print(f"Class average: {class_average(records):.2f}%")
            elif choice == "6":
                roll = input("Roll number: ").strip()
                report = report_for_student(records, roll)
                print(report)
                from pathlib import Path
                report_dir = Path(__file__).resolve().parents[2] / "reports"
                report_dir.mkdir(exist_ok=True)
                safe_roll = "".join(c for c in roll if c.isalnum() or c in "-_")
                (report_dir / f"report_{safe_roll}.txt").write_text(report, encoding="utf-8")
                print(f"Report saved in reports/report_{safe_roll}.txt")
            elif choice == "7":
                if not records:
                    print("No student records available.")
                for student in sorted_students(records):
                    show_student(student)
            elif choice == "8":
                save_data(records)
                print("Records saved.")
            elif choice == "9":
                records = load_data()
                print(f"Loaded {len(records)} student record(s).")
            elif choice == "0":
                save_data(records)
                print("All records saved. Goodbye!")
                break
            else:
                print("Invalid menu choice. Select 0 to 9.")
        except (ValueError, LookupError, OSError) as exc:
            print(f"Error: {exc}")
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Saving records before exit.")
            save_data(records)
            break


if __name__ == "__main__":
    run()
