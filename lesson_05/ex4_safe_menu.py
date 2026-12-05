# Exercise 4: A menu that survives bad input
#
# This is the gradebook menu from Lesson 4, and add_grade now raises errors.
# Right now, typing "abc" as a grade, a grade of 150, or an ID that doesn't
# exist crashes the whole program.
#
# Change option 2 in main() so that, instead of crashing, it prints:
#   No student with ID s9          (for an unknown ID)
#   Invalid grade: <the message>   (for "abc" or 150)
# and the menu carries on.
#
# Try it yourself: python lesson_05/ex4_safe_menu.py
# Check your work:  pytest lesson_05


class StudentNotFoundError(Exception):
    pass


def add_student(students: dict, name: str) -> str:
    student_id = f"s{len(students) + 1}"
    students[student_id] = {"name": name, "grades": []}
    return student_id


def add_grade(students: dict, student_id: str, grade: int) -> None:
    if student_id not in students:
        raise StudentNotFoundError(student_id)
    if not 0 <= grade <= 100:
        raise ValueError("grade must be between 0 and 100")
    students[student_id]["grades"].append(grade)


def list_students(students: dict) -> list[str]:
    lines = []
    for student_id, s in students.items():
        grades = s["grades"]
        avg = sum(grades) / len(grades) if grades else 0.0
        lines.append(f"{student_id} {s['name']} {avg:.1f}")
    return lines


def main() -> None:
    students = {}
    while True:
        choice = input("1) Add student  2) Add grade  3) List  4) Quit: ")
        if choice == "1":
            print("Created", add_student(students, input("Name: ")))
        elif choice == "2":
            add_grade(students, input("ID: "), int(input("Grade: ")))
        elif choice == "3":
            for line in list_students(students):
                print(line)
        elif choice == "4":
            break


if __name__ == "__main__":
    main()
