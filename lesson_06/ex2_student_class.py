# Exercise 2: The Student class
#
# Write a dataclass called Student with these fields, in this order:
#   student_id  str
#   name        str
#   tutor       str or None, defaulting to None
#   grades      list of ints, defaulting to an empty list
#               (careful: use field(default_factory=list), not = [])
#
# And these methods:
#   add_grade(grade)  appends the grade, or raises ValueError if it's below 0 or above 100
#   average()         returns the average grade, or 0.0 if there are none
#   band()            returns "merit" (70+), "pass" (50+) or "fail", based on average()
#
# Example:
#   john = Student("s1", "John")
#   john.add_grade(72)
#   john.average()   # 72.0
#   john.band()      # "merit"
#
# Check your work:  pytest lesson_06

from dataclasses import dataclass, field

# Write your code below this line
