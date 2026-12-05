# Exercise 3: Extend the class report
#
# 1. Give every student dict a new key, "highest", holding their highest grade.
# 2. Create a variable called `merit_count`: the number of students whose
#    average is 70 or more. Try doing it with a comprehension.
#
# Check your work:  pytest lesson_03

students = [
    {"name": "John", "grades": [72, 65, 80]},
    {"name": "Bilal", "grades": [71, 64, 79]},
    {"name": "Sara", "grades": [45, 52, 40]},
    {"name": "Amira", "grades": [88, 91, 85]},
    {"name": "Zak", "grades": [55, 60, 58]},
]

for s in students:
    s["average"] = sum(s["grades"]) / len(s["grades"])

# Write your code below this line
