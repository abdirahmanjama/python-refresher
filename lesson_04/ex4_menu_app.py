# Exercise 4: The gradebook menu app
#
# main() is written for you. Your job:
#
# 1. Write the three functions below so the menu works.
# 2. Fix the last line of the file. Right now, main() runs as soon as the file
#    is imported, which starts the menu when you don't want it to. Make it only
#    run when the file is run directly. (Hint: __name__)
#
# Try it yourself: python lesson_04/ex4_menu_app.py
# Check your work:  pytest lesson_04


def add_student(students: dict, name: str) -> str:
    """Add {"name": name, "grades": []} under the next ID ("s1", "s2"...) and return the ID."""
    pass


def add_grade(students: dict, student_id: str, grade: int) -> None:
    """Append the grade to that student's list of grades."""
    pass


def list_students(students: dict) -> list[str]:
    """Return one line per student, like "s1 John 72.0".

    The number is their average to one decimal place (0.0 if they have no grades).
    """
    pass


def main() -> None:
    students = {}
    while True:
        choice = input("1) Add student  2) Add grade  3) List  4) Quit: ")
        if choice == "1":
            student_id = add_student(students, input("Name: "))
            print("Created", student_id)
        elif choice == "2":
            add_grade(students, input("ID: "), int(input("Grade: ")))
        elif choice == "3":
            for line in list_students(students):
                print(line)
        elif choice == "4":
            break


main()
