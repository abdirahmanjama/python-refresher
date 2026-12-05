# Exercise 3: The shared default bug
#
# Remember the shared-reference bug from Lesson 1? Here it is inside a class.
# Run this file: John gets a grade, and somehow Bilal has it too.
#
# Fix the class so every student gets their own list of grades.
# Keep `grades` as an optional parameter.
#
# Hint: the default value [] is created ONCE, when Python reads the def line,
# and every student that doesn't pass `grades` shares that same list.
#
# Check your work:  pytest lesson_06


class Student:
    def __init__(self, name, grades=[]):
        self.name = name
        self.grades = grades

    def add_grade(self, grade):
        self.grades.append(grade)


john = Student("John")
bilal = Student("Bilal")
john.add_grade(72)

print("John:", john.grades)
print("Bilal:", bilal.grades)
