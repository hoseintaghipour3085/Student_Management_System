
from models.student import Student
from models.graduate_student import GraduateStudent

from managers.student_manager import StudentManager
from analyzers.grade_analyzer import GradeAnalyzer

from exceptions.custom_errors import (
    InvalidGradeError,
    DuplicateStudentIDError,
    StudentNotFoundError
)


manager = StudentManager()
analyzer = GradeAnalyzer()


def add_student():
    print("\n--- Add Student ---")
    print("1. Regular Student")
    print("2. Graduate Student")

    student_type = input("Choose student type: ")

    if student_type not in ["1", "2"]:
        print("Invalid student type.")
        return

    name = input("Enter student name: ")

    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Student ID must be a number.")
        return

    if student_type == "1":
        student = Student(name, student_id)

    else:
        thesis_title = input("Enter thesis title: ")
        research_field = input("Enter research field: ")

        student = GraduateStudent(
            name,
            student_id,
            thesis_title,
            research_field
        )

    try:
        manager.add_student(student)
        print("Student added successfully.")

    except DuplicateStudentIDError as error:
        print(error)


def remove_student():
    print("\n--- Remove Student ---")

    try:
        student_id = int(input("Enter student ID: "))
        manager.remove_student(student_id)
        print("Student removed successfully.")

    except ValueError:
        print("Student ID must be a number.")

    except StudentNotFoundError as error:
        print(error)


def search_student():
    print("\n--- Search Student ---")

    try:
        student_id = int(input("Enter student ID: "))
        student = manager.find_student(student_id)
        student.display_info()

    except ValueError:
        print("Student ID must be a number.")

    except StudentNotFoundError as error:
        print(error)


def add_grade():
    print("\n--- Add Grade ---")

    try:
        student_id = int(input("Enter student ID: "))
        student = manager.find_student(student_id)

        grade = float(input("Enter grade (0-20): "))

        student.add_grade(grade)

        print("Grade added successfully.")

    except ValueError:
        print("Please enter valid numbers.")

    except StudentNotFoundError as error:
        print(error)

    except InvalidGradeError as error:
        print(error)


def show_all_students():
    print("\n--- All Students ---")
    manager.display_all_students()


def analyze_grades():
    print("\n--- Grade Analysis ---")

    all_grades = []

    for student in manager.students.values():
        all_grades.extend(student.grades)

    try:
        mean = analyzer.calculate_mean(all_grades)
        highest = analyzer.find_max_grade(all_grades)
        lowest = analyzer.find_min_grade(all_grades)

        print(f"Average Grade: {mean:.2f}")
        print(f"Highest Grade: {highest}")
        print(f"Lowest Grade: {lowest}")

    except ValueError as error:
        print(error)


def main():

    while True:

        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Add Grade")
        print("5. Show All Students")
        print("6. Analyze Grades")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            remove_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            add_grade()

        elif choice == "5":
            show_all_students()

        elif choice == "6":
            analyze_grades()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
