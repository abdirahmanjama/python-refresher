# Exercise 2: Fix the loop
#
# This countdown should print 5, 4, 3, 2, 1 and then "Lift off!".
# Instead it never stops. (If you run it, press Ctrl + C to kill it.)
#
# Work out why, and fix it by adding ONE line.
#
# Check your work:  pytest lesson_02

n = 5

while n > 0:
    print(n)

print("Lift off!")
