
import tempfile
import unittest
from pathlib import Path

from src.student_system.academic import (
    calculate_average,
    calculate_grade,
    attendance_percentage
)
from src.student_system.manager import (
    add_student,
    search_student,
    update_student,
    delete_student
)
from src.student_system.storage import load_data, save_data


def sample_student(roll="1"):
    return {
        "roll_no": roll,
        "name": "Test Student",
        "class_name": "FY",
        "subjects": ["Python", "Maths"],
        "marks": [80, 90],
        "attendance_attended": 8,
        "attendance_total": 10
    }


class AcademicTests(unittest.TestCase):

    def test_average(self):
        self.assertEqual(calculate_average([80, 100]), 90)

    def test_grade(self):
        self.assertEqual(calculate_grade(90), "A+")

    def test_attendance(self):
        self.assertEqual(attendance_percentage(8, 10), 80)

    def test_invalid_empty_average(self):
        with self.assertRaises(ValueError):
            calculate_average([])


class StudentTests(unittest.TestCase):

    def test_add_and_search(self):
        records = []
        add_student(records, sample_student())
        self.assertEqual(
            search_student(records, "1")["name"],
            "Test Student"
        )

    def test_duplicate_roll_rejected(self):
        records = [sample_student()]
        with self.assertRaises(ValueError):
            add_student(records, sample_student())

    def test_update(self):
        records = [sample_student()]
        update_student(records, "1", {"name": "Updated Name"})
        self.assertEqual(records[0]["name"], "Updated Name")

    def test_delete(self):
        records = [sample_student()]
        delete_student(records, "1")
        self.assertEqual(records, [])

    def test_missing_record(self):
        with self.assertRaises(LookupError):
            delete_student([], "404")


class StorageTests(unittest.TestCase):

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.json"
            expected = [sample_student()]
            save_data(expected, path)
            self.assertEqual(load_data(path), expected)

    def test_missing_file_creates_empty_store(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "new.json"
            self.assertEqual(load_data(path), [])
            self.assertTrue(path.exists())


if __name__ == "__main__":
    unittest.main()
