import json
import os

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
class StudentManager:
    def __init__(self):
        self.filename = "students.json"
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                try:
                    self.students = json.load(file)
                except json.JSONDecodeError:
                    self.students = []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student["student_id"] == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ")
        grade = input("Enter Student Grade: ")

        student = Student(student_id, name, grade)
        self.students.append(student.to_dict())
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("\nNo student records found!")
            return

        print("\n{:<10} {:<20} {:<10}".format("ID", "Name", "Grade"))
        print("-" * 40)

        for student in self.students:
            print("{:<10} {:<20} {:<10}".format(
                student["student_id"],
                student["name"],
                student["grade"]
            ))

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for student in self.students:
            if student["student_id"] == student_id:
                student["name"] = input("Enter New Name: ")
                student["grade"] = input("Enter New Grade: ")
                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student["student_id"] == student_id:
                self.students.remove(student)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found!")


def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            manager.update_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()