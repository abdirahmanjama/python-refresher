import pytest

FILE = "ready_check/student_repository.py"


def get_code(load_variables):
    v = load_variables(FILE)
    missing = [n for n in ["StudentNotFoundError", "Student", "StudentRepository", "report"] if n not in v]
    if missing:
        pytest.fail("Not created yet: " + ", ".join(missing))
    return v


def make(code, student_id, name, grades):
    student = code["Student"](student_id, name)
    for grade in grades:
        student.add_grade(grade)
    return student


def test_student(load_variables):
    code = get_code(load_variables)
    john = make(code, "s1", "John", [72, 65, 80])
    assert john.average() == pytest.approx(72.33, abs=0.01)
    assert code["Student"]("s2", "Zak").average() == 0.0
    with pytest.raises(ValueError):
        john.add_grade(101)


def test_students_have_separate_grades(load_variables):
    code = get_code(load_variables)
    a, b = code["Student"]("s1", "A"), code["Student"]("s2", "B")
    a.add_grade(50)
    assert b.grades == []


def test_add_and_get(load_variables):
    code = get_code(load_variables)
    repo = code["StudentRepository"]()
    john = make(code, "s1", "John", [])
    repo.add(john)
    assert repo.get("s1") is john


def test_get_missing_raises(load_variables):
    code = get_code(load_variables)
    with pytest.raises(code["StudentNotFoundError"]):
        code["StudentRepository"]().get("s99")


def test_duplicate_id_rejected(load_variables):
    code = get_code(load_variables)
    repo = code["StudentRepository"]()
    repo.add(make(code, "s1", "John", []))
    with pytest.raises(ValueError):
        repo.add(make(code, "s1", "Someone else", []))


def test_list_all(load_variables):
    code = get_code(load_variables)
    repo = code["StudentRepository"]()
    repo.add(make(code, "s1", "John", []))
    repo.add(make(code, "s2", "Bilal", []))
    names = sorted(s.name for s in repo.list_all())
    assert names == ["Bilal", "John"]


def test_delete(load_variables):
    code = get_code(load_variables)
    repo = code["StudentRepository"]()
    repo.add(make(code, "s1", "John", []))
    repo.delete("s1")
    assert repo.list_all() == []
    with pytest.raises(code["StudentNotFoundError"]):
        repo.delete("s1")


def test_report(load_variables):
    code = get_code(load_variables)
    repo = code["StudentRepository"]()
    repo.add(make(code, "s1", "John", [72, 65, 80]))
    repo.add(make(code, "s2", "Sara", [45, 52, 40]))
    repo.add(make(code, "s3", "Amira", [88, 91, 85]))
    repo.add(make(code, "s4", "Zak", [55, 60, 58]))
    assert code["report"](repo) == [
        "1. Amira 88.0 (merit)",
        "2. John 72.3 (merit)",
        "3. Zak 57.7 (pass)",
        "4. Sara 45.7 (fail)",
    ]


def test_runs_as_a_script(run_script):
    output = run_script(FILE)
    assert output.strip(), "Print something under if __name__ == \"__main__\""
