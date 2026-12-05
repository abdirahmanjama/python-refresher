# Exercise 3: Optional values and default parameters
#
# Check your work:  pytest lesson_04


def describe_tutor(tutor: str | None) -> str:
    """Return "Tutor: Ms Patel" if there is a tutor, or "No tutor yet" if tutor is None."""
    pass


def add_student(students: dict, name: str, tutor: str | None = None) -> str:
    """Add a student to the `students` dictionary and return their new ID.

    IDs go "s1", "s2", "s3"... based on how many students there already are.
    Each student is stored as: {"name": name, "grades": [], "tutor": tutor}

    Example:
        students = {}
        add_student(students, "John")            # returns "s1"
        add_student(students, "Bilal", "Ms Patel")  # returns "s2"
    """
    pass
