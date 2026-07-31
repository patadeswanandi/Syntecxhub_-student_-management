import json
import os

FILE_NAME = "students.json"


# ---------------- Student Class ---------------- #

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# ---------------- Student Manager Class ---------------- #

class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    # Load students from JSON
    def load_students(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    data = json.load(file)
                    self.students = [Student(**student) for student in data]
            except (json.JSONDecodeError, FileNotFoundError):
                self.students = []

    # Save students to JSON
    def save_students(self):
        with open(FILE_NAME, "w") as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)

    # Add Student
    def add_student(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ")
        grade = input("Enter Grade: ")

        new_student = Student(student_id, name, grade)
        self.students.append(new_student)
        self.save_students()

        print("Student Added Successfully!")

    # Update Student
    def update_student(self):
        student_id = input("Enter Student ID to Update: ")

        for student in self.students:
            if student.student_id == student_id:
                student.name = input("Enter New Name: ")
                student.grade = input("Enter New Grade: ")

                self.save_students()
                print("Student Updated Successfully!")
                return

        print("Student Not Found!")

    # Delete Student
    def delete_student(self):
        student_id = input("Enter Student ID to Delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()

                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")

    # List Students
    def list_students(self):
        if not self.students:
            print("\nNo Student Records Found!\n")
            return

        print("\n" + "=" * 50)
        print(f"{'Student ID':<15}{'Name':<20}{'Grade':<10}")
        print("=" * 50)

        for student in self.students:
            print(f"{student.student_id:<15}{student.name:<20}{student.grade:<10}")

        print("=" * 50)


# ---------------- Main Menu ---------------- #

def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.update_student()

        elif choice == "3":
            manager.delete_student()

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Thank You for Using Student Management System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()