import ast
from pathlib import Path

import pytest

FILE_RAISE = "lesson_05/ex2_raise_errors.py"
FILE_PARSE = "lesson_05/ex3_parse_grade.py"
FILE_MENU = "lesson_05/ex4_safe_menu.py"


# Exercise 2: Raise your own errors

def test_add_grade_stores_valid_grade(load_variables):
    add_grade = load_variables(FILE_RAISE)["add_grade"]
    students = {"s1": {"name": "John", "grades": []}}
    add_grade(students, "s1", 72)
    assert students["s1"]["grades"] == [72]


def test_add_grade_unknown_student(load_variables):
    v = load_variables(FILE_RAISE)
    with pytest.raises(v["StudentNotFoundError"]):
        v["add_grade"]({}, "s9", 70)


def test_add_grade_out_of_range(load_variables):
    add_grade = load_variables(FILE_RAISE)["add_grade"]
    students = {"s1": {"name": "John", "grades": []}}
    with pytest.raises(ValueError):
        add_grade(students, "s1", 150)
    with pytest.raises(ValueError):
        add_grade(students, "s1", -1)
    assert students["s1"]["grades"] == [], "Bad grades must not be stored"


# Exercise 3: Parse a grade

def test_parse_valid_grade(load_variables):
    parse_grade = load_variables(FILE_PARSE)["parse_grade"]
    assert parse_grade("72") == 72
    assert parse_grade(" 72 ") == 72


def test_parse_not_a_number(load_variables):
    parse_grade = load_variables(FILE_PARSE)["parse_grade"]
    with pytest.raises(ValueError, match="grade must be a whole number"):
        parse_grade("abc")


def test_parse_out_of_range(load_variables):
    parse_grade = load_variables(FILE_PARSE)["parse_grade"]
    with pytest.raises(ValueError, match="grade must be between 0 and 100"):
        parse_grade("150")


# Exercise 4: Safe menu

def test_menu_survives_bad_input(run_script):
    user_input = "1\nJohn\n2\ns9\n70\n2\ns1\nabc\n2\ns1\n150\n2\ns1\n72\n3\n4\n"
    output = run_script(FILE_MENU, user_input)
    assert "No student with ID s9" in output
    assert output.count("Invalid grade") == 2, (
        'Expected "Invalid grade" for both "abc" and 150'
    )
    assert "s1 John 72.0" in output, "The good grade should still be stored"


# Exercise 5: Your own tests

def test_you_wrote_at_least_four_tests():
    source = (Path(__file__).parent / "test_my_tests.py").read_text()
    tests = [
        node for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    ]
    assert len(tests) >= 4, (
        f"test_my_tests.py has {len(tests)} test(s). Add at least 3 more of your own."
    )
