# Lesson 6: Classes

Watch the Lesson 6 video first. Then work through these exercises in order.

```bash
pytest lesson_06
```

## Exercise 1: Predict the output (no checks)

```python
class Counter:
    def __init__(self):
        self.count = 0

    def add(self):
        self.count += 1

a = Counter()
b = Counter()
a.add()
a.add()
print(a.count, b.count)
```

## Exercise 2: The Student class

Open `ex2_student_class.py`. Turn a student dictionary into a proper class, with its data and behaviour together.

## Exercise 3: The shared default bug

Open `ex3_shared_default_bug.py`. The Lesson 1 shared-reference bug is back, hiding in a default parameter. Fix it.

## Exercise 4: Classes working together

Open `ex4_tutor.py`. Write a `Tutor` that holds `Student` objects.

## Done?

Post your `Student` class in **Show your work** on Skool. Why does it make sense to keep `average()` inside the class, rather than as a separate function?
