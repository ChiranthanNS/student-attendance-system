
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

    def test_mark_attendance(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": ["P"]
        }
        self.assertEqual(students["101"]["attendance"], ["P"])

    def test_attendance_percentage(self):
        students["101"] = {
            "name": "Rahul",
            "attendance": ["P", "P", "A", "P"]
        }
        percentage = (
            students["101"]["attendance"].count("P")
            / len(students["101"]["attendance"])
        ) * 100

        self.assertEqual(percentage, 75.0)


if __name__ == "__main__":
    unittest.main()
