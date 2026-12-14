import pytest

from grades import (
    calculate_average,
    get_highest_grade,
    get_status,
    is_valid_grade,
)


def test_calculate_average_multiple_grades():
    assert calculate_average([70, 80, 90]) == 80


def test_calculate_average_empty_list():
    assert calculate_average([]) == 0


def test_calculate_average_single_grade():
    assert calculate_average([73]) == 73


def test_get_highest_grade_multiple_grades():
    assert get_highest_grade([55, 92, 81]) == 92


def test_get_highest_grade_empty_list():
    assert get_highest_grade([]) == 0


def test_get_highest_grade_single_grade():
    assert get_highest_grade([64]) == 64


def test_is_valid_grade_accepts_boundary_and_passing_values():
    for grade in (0, 60, 100):
        assert is_valid_grade(grade) is True


def test_is_valid_grade_rejects_out_of_range_non_integer_and_boolean():
    for grade in (-1, 101, 75.5, True):
        assert is_valid_grade(grade) is False


def test_get_status_returns_passed_at_and_above_passing_boundary():
    for grade in (60, 100):
        assert get_status(grade) == "Passed"


def test_get_status_returns_failed_below_passing_boundary():
    for grade in (0, 59):
        assert get_status(grade) == "Failed"
