# Lesson 4: Functions

Watch the Lesson 4 video first. Then work through these exercises in order.

```bash
pytest lesson_04
```

## Exercise 1: Predict the output (no checks)

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("John"))
print(greet("John", "Hi"))
result = print("done")
print(result)
```

## Exercise 2: Write your first functions

Open `ex2_functions.py`. Write `average`, `band` and `format_student`. Notice how `format_student` reuses the other two.

## Exercise 3: Optional values and default parameters

Open `ex3_optional_values.py`. Handle a tutor that might be `None`, and give a parameter a default value.

## Exercise 4: The gradebook menu app

Open `ex4_menu_app.py`. Write the functions that make the menu work, then stop it starting on import with `if __name__ == "__main__":`. Run it yourself with `python lesson_04/ex4_menu_app.py`.

## Done?

Post your `ex4_menu_app.py` in **Show your work** on Skool. What happens if you type "abc" as a grade? That's Lesson 5.
