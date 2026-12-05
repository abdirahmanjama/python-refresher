# Used by Exercise 5. You don't need to change this file.


def average(grades: list[int]) -> float:
    """Return the average of the grades, or 0.0 if the list is empty."""
    if not grades:
        return 0.0
    return sum(grades) / len(grades)


def band(avg: float) -> str:
    """Return "merit" for 70 or more, "pass" for 50 or more, otherwise "fail"."""
    if avg >= 70:
        return "merit"
    if avg >= 50:
        return "pass"
    return "fail"
