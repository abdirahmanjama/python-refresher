from dataclasses import is_dataclass

import pytest

FILE_STUDENT = "lesson_06/ex2_student_class.py"
FILE_BUG = "lesson_06/ex3_shared_default_bug.py"
FILE_TUTOR = "lesson_06/ex4_tutor.py"


def get_class(variables: dict, name: str):
    assert name in variables, f"Create a class called {name}"
    return variables[name]


# Exercise 2: Student class

def test_student_is_a_dataclass(load_variables):
    Student = get_class(load_variables(FILE_STUDENT), "Student")
    assert is_dataclass(Student), "Put @dataclass above the class"


def test_student_fields_and_defaults(load_variables):
    Student = get_class(load_variables(FILE_STUDENT), "Student")
    john = Student("s1", "John")
    assert john.student_id == "s1"
    assert john.name == "John"
    assert john.tutor is None
    assert john.grades == []


def test_students_do_not_share_grades(load_variables):
    Student = get_class(load_variables(FILE_STUDENT), "Student")
    john, bilal = Student("s1", "John"), Student("s2", "Bilal")
    john.add_grade(72)
    assert bilal.grades == [], "Each student needs their own list. Use field(default_factory=list)"


def test_student_methods(load_variables):
    Student = get_class(load_variables(FILE_STUDENT), "Student")
    john = Student("s1", "John")
    assert john.average() == 0.0
    for grade in [72, 65, 80]:
        john.add_grade(grade)
    assert john.average() == pytest.approx(72.33, abs=0.01)
    assert john.band() == "merit"
    sara = Student("s3", "Sara", grades=[45, 52, 40])
    assert sara.band() == "fail"


def test_student_rejects_bad_grade(load_variables):
    Student = get_class(load_variables(FILE_STUDENT), "Student")
    john = Student("s1", "John")
    with pytest.raises(ValueError):
        john.add_grade(150)
    assert john.grades == []


# Exercise 3: Shared default bug

def test_shared_default_fixed(load_variables):
    v = load_variables(FILE_BUG)
    assert v["john"].grades == [72]
    assert v["bilal"].grades == [], "Bilal still has John's grade"


def test_grades_parameter_still_works(load_variables):
    Student = load_variables(FILE_BUG)["Student"]
    zak = Student("Zak", [55, 60])
    assert zak.grades == [55, 60], "Passing grades in should still work"


# Exercise 4: Tutor

def test_tutor_starts_empty(load_variables):
    v = load_variables(FILE_TUTOR)
    Tutor = get_class(v, "Tutor")
    tutor = Tutor("Ms Patel")
    assert tutor.name == "Ms Patel"
    assert tutor.average_of_students() == 0.0
    assert tutor.top_student() is None


def test_tutor_with_students(load_variables):
    v = load_variables(FILE_TUTOR)
    Tutor, Student = get_class(v, "Tutor"), v["Student"]
    tutor = Tutor("Ms Patel")
    tutor.add_student(Student("s1", "John", [72, 65, 80]))
    tutor.add_student(Student("s2", "Amira", [88, 91, 85]))
    assert tutor.average_of_students() == pytest.approx(80.17, abs=0.01)
    assert tutor.top_student().name == "Amira"


def test_tutors_do_not_share_students(load_variables):
    v = load_variables(FILE_TUTOR)
    Tutor, Student = get_class(v, "Tutor"), v["Student"]
    a, b = Tutor("Ms Patel"), Tutor("Mr Khan")
    a.add_student(Student("s1", "John", [70]))
    assert b.top_student() is None, "Each tutor needs their own list of students"
