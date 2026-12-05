# Exercise 2: Raise your own errors
#
# add_grade should refuse bad data instead of quietly storing it:
#   - if the student ID doesn't exist, raise StudentNotFoundError
#   - if the grade is below 0 or above 100, raise ValueError with a helpful message
#   - otherwise, append the grade
#
# Check your work:  pytest lesson_05


class StudentNotFoundError(Exception):
    """Raised when a student ID doesn't exist."""
    pass


def add_grade(students: dict, student_id: str, grade: int) -> None:
    pass
