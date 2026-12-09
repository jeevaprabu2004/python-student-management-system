import json
import os

FILE_NAME = "students.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    student_id = input("Enter student ID: ").strip()
    if any(student["id"] == student_id for student in students):
        print("Student ID already exists.")
        return

    name = input("Enter student name: ").strip()
    try:
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Please enter valid marks.")
        return

    students.append({"id": student_id, "name": name, "marks": marks})
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\nID       Name                 Marks")
    print("-" * 40)
    for student in students:
        print(f"{student['id']:<8} {student['name']:<20} {student['marks']:.2f}")


def search_student(students):
    student_id = input("Enter student ID to search: ").strip()
    for student in students:
        if student["id"] == student_id:
            print(f"ID: {student['id']} | Name: {student['name']} | Marks: {student['marks']}")
            return
    print("Student not found.")


def update_student(students):
    student_id = input("Enter student ID to update: ").strip()
    for student in students:
        if student["id"] == student_id:
            name = input(f"Enter new name [{student['name']}]: ").strip()
            marks_text = input(f"Enter new marks [{student['marks']}]: ").strip()
            if name:
                student["name"] = name
            if marks_text:
                try:
                    student["marks"] = float(marks_text)
                except ValueError:
                    print("Invalid marks. No changes saved.")
                    return
            save_students(students)
            print("Student updated successfully.")
            return
    print("Student not found.")


def delete_student(students):
    student_id = input("Enter student ID to delete: ").strip()
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully.")
            return
    print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Thank you for using the Student Management System!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
