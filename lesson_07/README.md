# Lesson 7: Modules and the standard library

Watch the Lesson 7 video first.

```bash
pytest lesson_07
```

## Exercise 1: Explore the standard library (no checks)

In a scratch file, try these and read what they print:

```python
from uuid import uuid4
from datetime import datetime, timezone

print(uuid4())
print(datetime.now(timezone.utc))
```

Where would an API use each of these?

## Exercise 2: Split the gradebook into a package

`gradebook_single.py` has the whole gradebook in one file. Split it into the `gradebook/` package:

| File | What goes in it |
| --- | --- |
| `gradebook/errors.py` | `StudentNotFoundError` |
| `gradebook/models.py` | `Student` and the imports it needs |
| `gradebook/repository.py` | `StudentRepository`, importing `Student` and `StudentNotFoundError` from the other two files |
| `gradebook/main.py` | Already done |

Each class should exist in **one** place only. Other files import it.

When the checks pass, run the menu from the top folder of the repo:

```bash
python -m lesson_07.gradebook.main
```

## Exercise 3: Poetry (no checks)

Make a new folder outside this repo and set up a project with Poetry:

```bash
pip install poetry
poetry new my-gradebook
cd my-gradebook
poetry add fastapi
```

Open `pyproject.toml` and find `fastapi`. That file is how a project records which packages it needs. The API course uses it.

## Done?

You've built the same gradebook seven different ways. Head to the **ready check** before starting the API course.
