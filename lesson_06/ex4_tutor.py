# Exercise 4: Classes working together
#
# The Student class is done for you. Write a Tutor class:
#
#   Tutor(name)                 creates a tutor with a name and an empty list of students
#   add_student(student)        adds a Student to this tutor's list
#   average_of_students()       the average of their students' averages, or 0.0 if none
#   top_student()               the Student with the highest average, or None if none
#
# A Tutor HAS students: one object holding others. That's called composition.
#
# Check your work:  pytest lesson_06

from dataclasses import dataclass, field


@dataclass
class Student:
    student_id: str
    name: str
    grades: list[int] = field(default_factory=list)

    def average(self) -> float:
        return sum(self.grades) / len(self.grades) if self.grades else 0.0


# Write your Tutor class below this line
