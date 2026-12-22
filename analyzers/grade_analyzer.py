
import numpy as np


class GradeAnalyzer:

    def _prepare_grades(self, grades):

        grades_array = np.array(grades, dtype=float)

        if grades_array.size == 0:
            raise ValueError("Grade list cannot be empty.")

        if not np.all(np.isfinite(grades_array)):
            raise ValueError("Grades must be finite numbers.")

        return grades_array

    def calculate_mean(self, grades):

        grades_array = self._prepare_grades(grades)

        return np.mean(grades_array)

    def find_max_grade(self, grades):

        grades_array = self._prepare_grades(grades)

        return np.max(grades_array)

    def find_min_grade(self, grades):

        grades_array = self._prepare_grades(grades)

        return np.min(grades_array)
