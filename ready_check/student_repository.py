# Ready check: build it yourself
#
# No starter code this time. If you can make every check pass without looking
# back at the lessons too much, you're ready for the API course.
#
# Write, in this file:
#
# 1. StudentNotFoundError, an exception.
#
# 2. Student, a dataclass with:
#      student_id: str
#      name: str
#      grades: list of ints, empty by default
#    and methods:
#      add_grade(grade)   raises ValueError outside 0-100, otherwise appends it
#      average()          0.0 if there are no grades
#
# 3. StudentRepository, which keeps students in a dictionary keyed by ID:
#      add(student)        saves a student; raises ValueError if that ID already exists
#      get(student_id)     returns the student, or raises StudentNotFoundError
#      list_all()          returns every student as a list
#      delete(student_id)  removes the student, or raises StudentNotFoundError
#
# 4. report(repo), a function that returns a list of lines, best average first:
#      ["1. Amira 88.0 (merit)", "2. John 72.3 (merit)", "3. Sara 45.7 (fail)"]
#    70+ is a merit, 50+ is a pass, anything lower is a fail.
#
# 5. Under if __name__ == "__main__": create two students, add them, fetch one,
#    print the report, and try fetching an ID that doesn't exist. Catch the
#    error and print a friendly message.
#
# Check your work:  pytest ready_check
#
# This is a simple version of the first layer of the Student Management API.

# Write your code below this line
