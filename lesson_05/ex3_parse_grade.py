# Exercise 3: Turn user input into a safe grade
#
# parse_grade takes the raw text a user typed and returns it as an int.
#
#   parse_grade("72")    returns 72
#   parse_grade(" 72 ")  returns 72          (ignore spaces around it)
#   parse_grade("abc")   raises ValueError("grade must be a whole number")
#   parse_grade("150")   raises ValueError("grade must be between 0 and 100")
#
# Hint: int("abc") already raises a ValueError, but its message isn't friendly.
# Catch it with try/except and raise your own ValueError with a better message.
#
# Check your work:  pytest lesson_05


def parse_grade(text: str) -> int:
    pass
