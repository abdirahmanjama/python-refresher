# The menu. This file is finished: once errors.py, models.py and repository.py
# are filled in, run it from the top folder of the repo with:
#
#     python -m lesson_07.gradebook.main

from .errors import StudentNotFoundError
from .models import Student
from .repository import StudentRepository


def main() -> None:
    repo = StudentRepository()
    while True:
        choice = input("1) Add student  2) Add grade  3) List  4) Quit: ")
        if choice == "1":
            student = Student(input("Name: "))
            repo.add(student)
            print("Created", student.student_id)
        elif choice == "2":
            try:
                repo.get(input("ID: ")).add_grade(int(input("Grade: ")))
            except StudentNotFoundError as e:
                print("No student with ID", e)
            except ValueError as e:
                print("Invalid grade:", e)
        elif choice == "3":
            for s in repo.list_all():
                print(s.student_id, s.name, f"{s.average():.1f}")
        elif choice == "4":
            break


if __name__ == "__main__":
    main()
