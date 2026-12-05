FILE_RECORD = "lesson_01/ex2_bilal_record.py"
FILE_CARD = "lesson_01/ex3_student_card.py"
FILE_REFERENCE = "lesson_01/ex4_shared_reference.py"


# Exercise 2: Bilal's record

def test_simple_values_have_the_right_types(load_variables):
    v = load_variables(FILE_RECORD)
    for name in ["name", "age", "average_grade", "is_enrolled", "tutor"]:
        assert name in v, f"Create a variable called `{name}`"
    assert v["name"] == "Bilal"
    assert type(v["age"]) is int, "`age` should be an int"
    assert type(v["average_grade"]) is float, "`average_grade` should be a float"
    assert v["is_enrolled"] is True, "`is_enrolled` should be the boolean True"
    assert v["tutor"] is None, "Bilal has no tutor yet. Which value means 'nothing yet'?"


def test_collections_have_the_right_types(load_variables):
    v = load_variables(FILE_RECORD)
    assert "grades" in v, "Create a variable called `grades`"
    assert v["grades"] == [71, 64, 79], "`grades` should be the list [71, 64, 79]"
    assert "subjects" in v, "Create a variable called `subjects`"
    assert isinstance(v["subjects"], set), "`subjects` should be a set (curly brackets)"
    assert v["subjects"] == {"Maths", "Physics"}


def test_bilal_dictionary(load_variables):
    v = load_variables(FILE_RECORD)
    assert "bilal" in v, "Create a dictionary called `bilal`"
    bilal = v["bilal"]
    assert isinstance(bilal, dict), "`bilal` should be a dictionary"
    assert set(bilal) == {"name", "age", "grades", "subjects", "tutor"}, (
        "`bilal` should have exactly these keys: name, age, grades, subjects, tutor"
    )
    assert bilal["name"] == "Bilal"
    assert bilal["grades"] == [71, 64, 79]
    assert bilal["tutor"] is None


# Exercise 3: Student card

def test_student_card_prints_the_sentence(run_script):
    output = run_script(FILE_CARD, "Bilal\n20\n71.5\n")
    assert "Bilal is 20, average 71.5" in output, (
        "Expected the line: Bilal is 20, average 71.5"
    )


def test_student_card_converts_age_to_int(run_script):
    output = run_script(FILE_CARD, "Sara\n18\n64.0\n")
    assert "Next year Sara will be 19" in output, (
        "Expected the line: Next year Sara will be 19. "
        "Did you convert the age with int()?"
    )


# Exercise 4: Shared reference

def test_b_is_a_separate_copy(load_variables):
    v = load_variables(FILE_REFERENCE)
    assert v["b"] == [1, 2, 3], "`b` should end up as [1, 2, 3]"
    assert v["a"] == [1, 2], (
        "`a` changed too, so `a` and `b` still point at the same list. "
        "How do you make a copy?"
    )
