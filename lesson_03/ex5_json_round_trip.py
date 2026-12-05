# Exercise 5: JSON round trip
#
# 1. Turn the whole `ranked` list into a JSON string. Store it in `as_json`.
# 2. Turn `as_json` back into Python data. Store it in `restored`.
# 3. Print the first student's name from `restored`.
#
# This is what an API does on every request: Python data -> JSON -> Python data.
#
# Check your work:  pytest lesson_03

import json

ranked = [
    {"name": "Amira", "average": 88.0, "tutor": None},
    {"name": "John", "average": 72.3, "tutor": "Ms Patel"},
    {"name": "Bilal", "average": 71.3, "tutor": None},
]

# Write your code below this line
