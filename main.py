
students = {}



def add_student():
    roll_no = input("Enter roll number: ").strip()
    name = input("Enter student name: ").strip()

    if not roll_no or not name:
        print("Roll number and name cannot be empty!")
    elif roll_no in students:
        print("Student already exists!")
    else:
        students[roll_no] = {
            "name": name,
            "attendance": []
        }
        print("Student added successfully!")


def mark_attendance():
    roll_no = input("Enter roll number: ")

    if roll_no not in students:
        print("Student not found!")
        return

    status = input("Enter P for Present or A for Absent: ").upper()

    if status not in ["P", "A"]:
        print("Invalid attendance status!")
        return

    students[roll_no]["attendance"].append(status)
    print("Attendance marked successfully!")


def display_students():
    if not students:
        print("No students found!")
        return

    for roll_no, details in students.items():
        print(f"{roll_no} - {details['name']}")


def attendance_percentage():
    roll_no = input("Enter roll number: ")

    if roll_no not in students:
        print("Student not found!")
        return

    records = students[roll_no]["attendance"]

    if not records:
        print("No attendance records available!")
        return

    present = records.count("P")
    percentage = (present / len(records)) * 100

    print(f"Attendance: {percentage:.2f}%")


def main():
    while True:
        print("\n===== STUDENT ATTENDANCE SYSTEM =====")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. Display Students")
        print("4. Attendance Percentage")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            display_students()
        elif choice == "4":
            attendance_percentage()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
