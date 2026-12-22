
from exceptions.custom_errors import InvalidGradeError


class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):

        if isinstance(grade, bool) or not isinstance(grade, (int, float)):
            raise InvalidGradeError("Grade must be a number.")

        if not 0 <= grade <= 20:
            raise InvalidGradeError("Grade must be between 0 and 20.")

        self.grades.append(grade)

    def calculate_average(self):

        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)

    def display_info(self):

        print("\n--- Student Information ---")
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Grades: {self.grades}")
        print(f"Average: {self.calculate_average():.2f}")
