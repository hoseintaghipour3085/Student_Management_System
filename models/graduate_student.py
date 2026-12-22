
from models.student import Student


class GraduateStudent(Student):

    def __init__(self, name, student_id, thesis_title, research_field):

        super().__init__(name, student_id)

        self.thesis_title = thesis_title
        self.research_field = research_field

    def display_info(self):

        super().display_info()

        print(f"Thesis Title: {self.thesis_title}")
        print(f"Research Field: {self.research_field}")
