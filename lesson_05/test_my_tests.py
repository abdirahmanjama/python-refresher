# Exercise 5: Write your own tests
#
# Up to now, the checks were written for you. This time you write them.
# Every function in this file whose name starts with test_ is a test.
# pytest runs it, and it passes if every assert inside is true.
#
# One test is done for you. Add at least 3 more for average() and band()
# in grades.py. Think about edge cases: an empty list, exactly 70, exactly 50.
#
# Run them:  pytest lesson_05/test_my_tests.py

from grades import average, band


def test_average_of_three_grades():
    assert average([60, 70, 80]) == 70.0


# Write your tests below this line
