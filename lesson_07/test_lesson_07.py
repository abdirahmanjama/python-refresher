import importlib
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent


def load(module: str):
    try:
        return importlib.import_module(f"lesson_07.gradebook.{module}")
    except Exception as error:
        pytest.fail(f"Couldn't import gradebook/{module}.py: {type(error).__name__}: {error}")


def need(module, name: str, filename: str):
    assert hasattr(module, name), f"{name} should be defined in gradebook/{filename}"
    return getattr(module, name)


def test_errors_module():
    errors = load("errors")
    error_class = need(errors, "StudentNotFoundError", "errors.py")
    assert issubclass(error_class, Exception)


def test_models_module():
    models = load("models")
    Student = need(models, "Student", "models.py")
    john = Student("John")
    assert john.name == "John"
    assert isinstance(john.student_id, str) and len(john.student_id) == 36, (
        "student_id should be generated automatically with uuid4"
    )
    assert isinstance(john.created_at, datetime)
    assert john.created_at.tzinfo is not None, "created_at should include a timezone (UTC)"
    assert Student("Bilal").student_id != john.student_id, "Every student needs a different ID"


def test_repository_uses_the_shared_error():
    errors, repository = load("errors"), load("repository")
    StudentRepository = need(repository, "StudentRepository", "repository.py")
    with pytest.raises(errors.StudentNotFoundError):
        StudentRepository().get("missing")
    # If this fails, repository.py probably defines its own copy of the error
    # instead of importing it from errors.py.


def test_repository_add_get_list():
    models, repository = load("models"), load("repository")
    repo = need(repository, "StudentRepository", "repository.py")()
    john = need(models, "Student", "models.py")("John")
    repo.add(john)
    assert repo.get(john.student_id) is john
    assert repo.list_all() == [john]


def test_repository_save_and_load(tmp_path):
    models, repository = load("models"), load("repository")
    StudentRepository = need(repository, "StudentRepository", "repository.py")
    repo = StudentRepository()
    john = need(models, "Student", "models.py")("John", tutor="Ms Patel", grades=[72, 65])
    repo.add(john)
    path = tmp_path / "students.json"
    repo.save(str(path))

    fresh = StudentRepository()
    fresh.load(str(path))
    restored = fresh.get(john.student_id)
    assert restored.name == "John"
    assert restored.tutor == "Ms Patel"
    assert restored.grades == [72, 65]


def test_menu_runs_as_a_module():
    result = subprocess.run(
        [sys.executable, "-m", "lesson_07.gradebook.main"],
        input="1\nJohn\n3\n4\n",
        capture_output=True,
        text=True,
        timeout=5,
        cwd=ROOT,
    )
    assert result.returncode == 0, f"The menu crashed:\n\n{result.stderr}"
    assert "John 0.0" in result.stdout
