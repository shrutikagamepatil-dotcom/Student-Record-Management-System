"""Academic calculations and report generation."""


def calculate_average(marks):
    """Return the arithmetic mean of a non-empty sequence of marks."""
    if not marks:
        raise ValueError("At least one mark is required.")
    return sum(marks) / len(marks)


def calculate_grade(average):
    """Convert an average mark (0-100) into a letter grade."""
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= 40:
        return "E"
    return "F"


def attendance_percentage(attended, total):
    """Calculate attendance percentage safely."""
    if total < 0 or attended < 0 or attended > total:
        raise ValueError("Attendance values must satisfy 0 <= attended <= total.")
    if total == 0:
        return 0.0
    return attended / total * 100


def generate_report(student):
    """Build a readable report card string for one student."""
    marks = student["marks"]
    average = calculate_average(marks) if marks else 0.0
    grade = calculate_grade(average)
    attendance = attendance_percentage(
        student.get("attendance_attended", 0),
        student.get("attendance_total", 0),
    )
    subject_lines = "\n".join(
        f"  - {subject}: {mark}/100"
        for subject, mark in zip(student["subjects"], marks)
    ) or "  No marks entered"
    return (
        "STUDENT REPORT CARD\n"
        "===================\n"
        f"Name: {student['name']}\n"
        f"Roll number: {student['roll_no']}\n"
        f"Class/Division: {student['class_name']}\n"
        f"Subjects and marks:\n{subject_lines}\n"
        f"Average: {average:.2f}%\n"
        f"Grade: {grade}\n"
        f"Attendance: {attendance:.2f}%\n"
    )
