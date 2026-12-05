# Exercise 2 starts from this file. Everything is in one place, and it works,
# but it's getting long. Your job is to split it into the gradebook/ package.
# See lesson_07/README.md for exactly what goes where.

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


class StudentNotFoundError(Exception):
    pass


@dataclass
class Student:
    name: str
    tutor: str | None = None
    grades: list[int] = field(default_factory=list)
    student_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def add_grade(self, grade: int) -> None:
        if not 0 <= grade <= 100:
            raise ValueError("grade must be between 0 and 100")
        self.grades.append(grade)

    def average(self) -> float:
        return sum(self.grades) / len(self.grades) if self.grades else 0.0


class StudentRepository:
    def __init__(self) -> None:
        self._students: dict[str, Student] = {}

    def add(self, student: Student) -> None:
        self._students[student.student_id] = student

    def get(self, student_id: str) -> Student:
        if student_id not in self._students:
            raise StudentNotFoundError(student_id)
        return self._students[student_id]

    def list_all(self) -> list[Student]:
        return list(self._students.values())

    def save(self, path: str) -> None:
        data = [
            {"student_id": s.student_id, "name": s.name, "tutor": s.tutor, "grades": s.grades}
            for s in self._students.values()
        ]
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    def load(self, path: str) -> None:
        with open(path) as f:
            data = json.load(f)
        self._students = {}
        for item in data:
            self.add(Student(
                name=item["name"],
                tutor=item["tutor"],
                grades=item["grades"],
                student_id=item["student_id"],
            ))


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
