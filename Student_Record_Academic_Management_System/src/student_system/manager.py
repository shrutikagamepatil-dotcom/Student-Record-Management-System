"""Student CRUD operations and input validation."""
from .academic import calculate_average, calculate_grade, generate_report


def validate_marks(marks):
    if not marks:
        raise ValueError("Enter at least one subject mark.")
    for mark in marks:
        if not isinstance(mark, (int, float)) or isinstance(mark, bool) or not 0 <= mark <= 100:
            raise ValueError("Every mark must be a number between 0 and 100.")


def validate_student(student):
    required = ("roll_no", "name", "class_name", "subjects", "marks")
    if any(key not in student for key in required):
        raise ValueError("Student record is missing a required field.")
    if not str(student["roll_no"]).strip():
        raise ValueError("Roll number cannot be blank.")
    if not str(student["name"]).strip():
        raise ValueError("Student name cannot be blank.")
    if len(student["subjects"]) != len(student["marks"]):
        raise ValueError("Each subject must have exactly one mark.")
    validate_marks(student["marks"])
    attended = student.get("attendance_attended", 0)
    total = student.get("attendance_total", 0)
    if not isinstance(attended, int) or not isinstance(total, int):
        raise ValueError("Attendance values must be whole numbers.")
    if total < 0 or attended < 0 or attended > total:
        raise ValueError("Attendance must satisfy 0 <= attended <= total.")


def search_student(records, roll_no):
    """Find a student by roll number; return None when not found."""
    target = str(roll_no).strip().casefold()
    return next((s for s in records if str(s["roll_no"]).casefold() == target), None)


def add_student(records, student):
    validate_student(student)
    if search_student(records, student["roll_no"]):
        raise ValueError(f"Roll number {student['roll_no']} already exists.")
    records.append(student)
    return student


def update_student(records, roll_no, updates):
    student = search_student(records, roll_no)
    if student is None:
        raise LookupError(f"No student found with roll number {roll_no}.")
    updated = {**student, **updates}
    validate_student(updated)
    student.clear()
    student.update(updated)
    return student


def delete_student(records, roll_no):
    student = search_student(records, roll_no)
    if student is None:
        raise LookupError(f"No student found with roll number {roll_no}.")
    records.remove(student)
    return student


def class_average(records):
    averages = [
        calculate_average(s["marks"])
        for s in records if s.get("marks")
    ]
    return sum(averages) / len(averages) if averages else 0.0


def sorted_students(records):
    return sorted(records, key=lambda s: (s["name"].casefold(), str(s["roll_no"])))


def report_for_student(records, roll_no):
    student = search_student(records, roll_no)
    if student is None:
        raise LookupError(f"No student found with roll number {roll_no}.")
    return generate_report(student)
