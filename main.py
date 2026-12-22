
from models.student import Student
from models.graduate_student import GraduateStudent

from managers.student_manager import StudentManager
from analyzers.grade_analyzer import GradeAnalyzer

from exceptions.custom_errors import (
    InvalidGradeError,
    DuplicateStudentIDError,
    StudentNotFoundError
)


def main():

    # Create manager and analyzer
    manager = StudentManager()
    analyzer = GradeAnalyzer()

    # Create students
    student1 = Student("Hossein", 401234)

    student2 = Student("Ali", 401235)

    graduate1 = GraduateStudent(
        "Sara",
        401236,
        "Artificial Intelligence",
        "Computer Science"
    )

    # Add students
    try:
        manager.add_student(student1)
        manager.add_student(student2)
        manager.add_student(graduate1)

        print("Students added successfully.")

    except DuplicateStudentIDError as error:
        print(error)

    # Add grades
    try:
        student1.add_grade(18)
        student1.add_grade(16)
        student1.add_grade(20)

        student2.add_grade(15)
        student2.add_grade(17)
        student2.add_grade(19)

        graduate1.add_grade(19)
        graduate1.add_grade(20)
        graduate1.add_grade(18)

        print("Grades added successfully.")

    except InvalidGradeError as error:
        print(error)

    # Display all students
    print("\n========== ALL STUDENTS ==========")

    manager.display_all_students()

    # Search student
    print("\n========== SEARCH STUDENT ==========")

    try:
        found_student = manager.find_student(401234)
        found_student.display_info()

    except StudentNotFoundError as error:
        print(error)

    # Analyze grades
    print("\n========== GRADE ANALYSIS ==========")

    all_grades = []

    for student in manager.students.values():
        all_grades.extend(student.grades)

    try:
        print(f"Mean Grade: {analyzer.calculate_mean(all_grades):.2f}")
        print(f"Highest Grade: {analyzer.find_max_grade(all_grades)}")
        print(f"Lowest Grade: {analyzer.find_min_grade(all_grades)}")

    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
