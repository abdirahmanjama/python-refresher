FILE_LOOP = "lesson_02/ex2_fix_the_loop.py"
FILE_FIZZBUZZ = "lesson_02/ex3_fizzbuzz.py"
FILE_CALCULATOR = "lesson_02/ex4_grade_calculator.py"


def lines(output: str) -> list[str]:
    return [line.strip() for line in output.strip().splitlines() if line.strip()]


# Exercise 2: Fix the loop

def test_countdown_stops(run_script):
    output = run_script(FILE_LOOP, timeout=2)
    assert lines(output) == ["5", "4", "3", "2", "1", "Lift off!"], (
        "Expected 5, 4, 3, 2, 1 and then Lift off!, one per line"
    )


# Exercise 3: FizzBuzz

def expected_fizzbuzz() -> list[str]:
    result = []
    for n in range(1, 31):
        if n % 15 == 0:
            result.append("FizzBuzz")
        elif n % 3 == 0:
            result.append("Fizz")
        elif n % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(n))
    return result


def test_fizzbuzz_prints_30_lines(run_script):
    output = lines(run_script(FILE_FIZZBUZZ))
    assert len(output) == 30, f"Expected 30 lines, got {len(output)}"


def test_fizzbuzz_values(run_script):
    output = lines(run_script(FILE_FIZZBUZZ))
    expected = expected_fizzbuzz()
    for number, (got, want) in enumerate(zip(output, expected), start=1):
        assert got == want, f"For {number}, expected {want!r} but got {got!r}"


# Exercise 4: Grade calculator

def test_calculator_still_prints_average(run_script):
    output = run_script(FILE_CALCULATOR, "John\n72\n65\n80\ndone\n")
    assert "John's average: 72.3" in output


def test_calculator_prints_highest_and_lowest(run_script):
    output = run_script(FILE_CALCULATOR, "John\n72\n65\n80\ndone\n")
    assert "Highest: 80" in output, "Expected the line: Highest: 80"
    assert "Lowest: 65" in output, "Expected the line: Lowest: 65"


def test_calculator_counts_merits(run_script):
    output = run_script(FILE_CALCULATOR, "John\n72\n65\n80\ndone\n")
    assert "Merits: 2" in output, "Expected the line: Merits: 2 (grades of 70 or more)"


def test_calculator_works_for_other_grades(run_script):
    output = run_script(FILE_CALCULATOR, "Sara\n45\n90\n70\n50\ndone\n")
    assert "Highest: 90" in output
    assert "Lowest: 45" in output
    assert "Merits: 2" in output, "70 counts as a merit"
