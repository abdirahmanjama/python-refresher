"""Shared helpers for the exercise checks. You don't need to edit this file."""

import runpy
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent


def _path(relative: str) -> Path:
    return ROOT / relative


@pytest.fixture
def run_script():
    """Run an exercise file like a user would, typing `user_input` into it.

    Returns everything the program printed.
    """

    def _run(relative: str, user_input: str = "", timeout: int = 5) -> str:
        try:
            result = subprocess.run(
                [sys.executable, str(_path(relative))],
                input=user_input,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            pytest.fail(
                f"{relative} was still running after {timeout} seconds. "
                "Have you got an infinite loop, or is it waiting for input?"
            )
        if result.returncode != 0:
            pytest.fail(f"{relative} crashed:\n\n{result.stderr}")
        return result.stdout

    return _run


@pytest.fixture
def load_variables():
    """Run an exercise file and hand back the variables it created."""

    def _load(relative: str) -> dict:
        try:
            return runpy.run_path(str(_path(relative)))
        except OSError as error:
            if "stdin" in str(error):
                pytest.fail(
                    f"{relative} asked for input() when it was loaded. "
                    "Code that asks for input should only run when the file is "
                    'run directly: put it under if __name__ == "__main__":'
                )
            pytest.fail(f"{relative} crashed: {type(error).__name__}: {error}")
        except Exception as error:  # show the learner what went wrong
            pytest.fail(f"{relative} crashed: {type(error).__name__}: {error}")

    return _load
