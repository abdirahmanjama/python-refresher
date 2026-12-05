# Exercise 4: Extend the grade calculator
#
# This is the grade calculator from the Lesson 2 video.
# After the average line, make it also print exactly these three lines:
#
#   Highest: 80
#   Lowest: 65
#   Merits: 2
#
# (for the grades 72, 65 and 80; "Merits" is how many grades are 70 or more)
#
# Do it with a loop first. Then, if you like, try max() and min().
#
# Check your work:  pytest lesson_02

name = input("Student name: ")
grades = []

while True:
    entry = input("Grade (or 'done'): ")
    if entry == "done":
        break
    grade = int(entry)
    if grade < 0 or grade > 100:
        print("Grades must be between 0 and 100")
        continue
    grades.append(grade)

if not grades:
    print(f"No grades entered for {name}")
else:
    for grade in grades:
        if grade >= 70:
            band = "merit"
        elif grade >= 50:
            band = "pass"
        else:
            band = "fail"
        print(f"{grade}: {band}")

    average = sum(grades) / len(grades)
    print(f"{name}'s average: {average:.1f}")

    # Write your code below this line (keep it indented inside the else)
