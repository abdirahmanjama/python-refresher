FILE_KEY = "lesson_03/ex2_missing_key.py"
FILE_REPORT = "lesson_03/ex3_extend_report.py"
FILE_BANDS = "lesson_03/ex4_group_by_band.py"
FILE_JSON = "lesson_03/ex5_json_round_trip.py"


# Exercise 2: Missing key

def test_prints_no_email_instead_of_crashing(run_script):
    output = run_script(FILE_KEY)
    assert output.strip() == "no email", 'Expected it to print: no email'


# Exercise 3: Extend the report

def test_every_student_has_highest(load_variables):
    v = load_variables(FILE_REPORT)
    for s in v["students"]:
        assert "highest" in s, f'{s["name"]} has no "highest" key'
        assert s["highest"] == max(s["grades"]), (
            f'{s["name"]}\'s highest should be {max(s["grades"])}'
        )


def test_merit_count(load_variables):
    v = load_variables(FILE_REPORT)
    assert "merit_count" in v, "Create a variable called `merit_count`"
    assert v["merit_count"] == 3, (
        "Three students (John, Bilal and Amira) have an average of 70 or more"
    )


# Exercise 4: Group by band

def test_bands(load_variables):
    v = load_variables(FILE_BANDS)
    assert "bands" in v, "Create a dictionary called `bands`"
    bands = v["bands"]
    assert set(bands) == {"merit", "pass", "fail"}, (
        'bands should have exactly the keys "merit", "pass" and "fail"'
    )
    assert bands["merit"] == ["John", "Bilal", "Amira"]
    assert bands["pass"] == ["Zak"]
    assert bands["fail"] == ["Sara"]


# Exercise 5: JSON round trip

def test_as_json_is_a_string(load_variables):
    v = load_variables(FILE_JSON)
    assert "as_json" in v, "Create a variable called `as_json`"
    assert isinstance(v["as_json"], str), "`as_json` should be a string. Did you use json.dumps?"
    assert "null" in v["as_json"], "In JSON, Python's None should appear as null"


def test_restored_matches_the_original(load_variables):
    v = load_variables(FILE_JSON)
    assert "restored" in v, "Create a variable called `restored`"
    assert v["restored"] == v["ranked"], "`restored` should be equal to `ranked`"


def test_prints_first_name(run_script):
    output = run_script(FILE_JSON)
    assert "Amira" in output, "Print the first student's name from `restored`"
