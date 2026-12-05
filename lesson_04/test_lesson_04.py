from pathlib import Path

import pytest

FILE_FUNCTIONS = "lesson_04/ex2_functions.py"
FILE_OPTIONAL = "lesson_04/ex3_optional_values.py"
FILE_MENU = "lesson_04/ex4_menu_app.py"


# Exercise 2: Functions

def test_average(load_variables):
    average = load_variables(FILE_FUNCTIONS)["average"]
    assert average([72, 65, 80]) == pytest.approx(72.333, abs=0.01)
    assert average([]) == 0.0, "An empty list should give 0.0, not crash"


def test_band(load_variables):
    band = load_variables(FILE_FUNCTIONS)["band"]
    assert band(85) == "merit"
    assert band(70) == "merit", "70 is a merit"
    assert band(50) == "pass", "50 is a pass"
    assert band(49.9) == "fail"


def test_format_student(load_variables):
    format_student = load_variables(FILE_FUNCTIONS)["format_student"]
    assert format_student("John", [72, 65, 80]) == "John: 72.3 (merit)"
    assert format_student("Sara", [45, 52, 40]) == "Sara: 45.7 (fail)"


# Exercise 3: Optional values

def test_describe_tutor(load_variables):
    describe_tutor = load_variables(FILE_OPTIONAL)["describe_tutor"]
    assert describe_tutor("Ms Patel") == "Tutor: Ms Patel"
    assert describe_tutor(None) == "No tutor yet"


def test_add_student_ids_and_default_tutor(load_variables):
    add_student = load_variables(FILE_OPTIONAL)["add_student"]
    students = {}
    assert add_student(students, "John") == "s1"
    assert add_student(students, "Bilal", "Ms Patel") == "s2"
    assert students["s1"] == {"name": "John", "grades": [], "tutor": None}, (
        "Without a tutor argument, tutor should default to None"
    )
    assert students["s2"]["tutor"] == "Ms Patel"


# Exercise 4: Menu app

def test_menu_does_not_start_on_import():
    source = (Path(__file__).parent / "ex4_menu_app.py").read_text()
    assert 'if __name__ == "__main__":' in source or "if __name__ == '__main__':" in source, (
        'Wrap the last line in: if __name__ == "__main__":'
    )


def test_menu_functions(load_variables):
    v = load_variables(FILE_MENU)
    students = {}
    assert v["add_student"](students, "John") == "s1"
    v["add_grade"](students, "s1", 72)
    v["add_grade"](students, "s1", 65)
    assert v["list_students"](students) == ["s1 John 68.5"]


def test_menu_lists_student_with_no_grades(load_variables):
    v = load_variables(FILE_MENU)
    students = {}
    v["add_student"](students, "Zak")
    assert v["list_students"](students) == ["s1 Zak 0.0"]


def test_menu_end_to_end(run_script):
    output = run_script(FILE_MENU, "1\nJohn\n2\ns1\n72\n3\n4\n")
    assert "Created s1" in output
    assert "s1 John 72.0" in output
