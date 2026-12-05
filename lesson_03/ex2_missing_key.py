# Exercise 2: Fix the KeyError
#
# This crashes with a KeyError because John has no "email" key.
# Change the print line so it prints "no email" when the key is missing,
# and the email itself when it exists. Don't use an `if`.
#
# Hint: dictionaries have a method that lets you give a default value.
#
# Check your work:  pytest lesson_03

student = {"name": "John", "age": 19, "grades": [72, 65, 80]}

print(student["email"])
