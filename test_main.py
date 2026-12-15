
import unittest
from main import students


class AttendanceTest(unittest.TestCase):

    def setUp(self):
        students.clear()

    def test_add_student(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": []
        }
        self.assertIn("101", students)

    def test_duplicate_student(self):
        students["101"] = {"name": "Rahul", "attendance": []}
        students["101"] = {"name": "Rahul", "attendance": []}
        self.assertEqual(len(students), 1)

    def test_present_attendance(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": ["P"]
        }
        self.assertEqual(students["101"]["attendance"].count("P"), 1)

    def test_absent_attendance(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": ["A"]
        }
        self.assertEqual(students["101"]["attendance"].count("A"), 1)

    def test_attendance_percentage(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": ["P", "P", "A", "P"]
        }
        records = students["101"]["attendance"]
        percentage = (records.count("P") / len(records)) * 100
        self.assertEqual(percentage, 75.0)

    def test_no_attendance(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": []
        }
        self.assertEqual(len(students["101"]["attendance"]), 0)


if __name__ == "__main__":
    unittest.main()
