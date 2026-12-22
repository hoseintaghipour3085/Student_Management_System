
from exceptions.custom_errors import (
    DuplicateStudentIDError,
    StudentNotFoundError
)


class StudentManager:

    def __init__(self):
        self.students = {}

    def add_student(self, student):

        student_id = student.student_id

        if student_id in self.students:
            raise DuplicateStudentIDError(
                f"Student ID {student_id} already exists."
            )

        self.students[student_id] = student

    def remove_student(self, student_id):

        if student_id not in self.students:
            raise StudentNotFoundError(
                f"Student {student_id} not found."
            )

        del self.students[student_id]

    def find_student(self, student_id):

        if student_id not in self.students:
            raise StudentNotFoundError(
                f"Student {student_id} not found."
            )

        return self.students[student_id]

    def display_all_students(self):

        if len(self.students) == 0:
            print("No students registered.")
            return

        for student in self.students.values():
            student.display_info()
