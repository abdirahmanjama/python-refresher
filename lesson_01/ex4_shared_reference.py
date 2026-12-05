# Exercise 4: The shared-reference bug
#
# We want `b` to be a separate copy of `a`, so adding 3 to `b`
# leaves `a` unchanged. Right now, `a` changes too.
#
# Run this file and look at the output. Then fix ONE line so that:
#   a is [1, 2]
#   b is [1, 2, 3]
#
# Check your work:  pytest lesson_01

a = [1, 2]
b = a
b.append(3)

print("a:", a)
print("b:", b)
