# Lesson 5: Errors, debugging and testing

Watch the Lesson 5 video first. Then work through these exercises in order.

```bash
pytest lesson_05
```

## Exercise 1: Debug it (no checks)

Set a breakpoint in `ex4_safe_menu.py` on the `add_grade` line in `main()`. Run it with the VS Code debugger (F5), add a student, then add a grade. When it pauses, look at `students` in the Variables panel. Step over the line and watch the grade appear.

## Exercise 2: Raise your own errors

Open `ex2_raise_errors.py`. Make `add_grade` refuse unknown students and impossible grades.

## Exercise 3: Turn user input into a safe grade

Open `ex3_parse_grade.py`. Catch Python's error and raise your own with a clearer message.

## Exercise 4: A menu that survives bad input

Open `ex4_safe_menu.py`. Use `try`/`except` so bad input prints a message instead of crashing.

## Exercise 5: Write your own tests

Open `test_my_tests.py`. Up to now the checks were written for you. Now you write some. Add at least 3 tests for `grades.py`.

## Done?

Post your tests from `test_my_tests.py` in **Show your work** on Skool. Which edge cases did you think of?
