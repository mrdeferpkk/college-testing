import pytest

from app.grade_calculator import GradeCalculator


@pytest.fixture
def calculator():
    return GradeCalculator()


@pytest.mark.parametrize("grades", [[], None, "grades", [1.5], [-1], [101]])
def test_invalid_grades(calculator, grades):
    with pytest.raises(ValueError):
        calculator.validate(grades)


def test_valid_grades(calculator):
    assert calculator.validate([0, 100]) is None


@pytest.mark.parametrize("grades,expected", [
    ([0, 100], 50),
    ([60, 61], 60.5),
])
def test_average(calculator, grades, expected):
    assert calculator.average(grades) == expected


@pytest.mark.parametrize("grades,expected", [
    ([90], "A"),
    ([89], "B"),
    ([82], "B"),
    ([81], "C"),
    ([74], "C"),
    ([73], "D"),
    ([64], "D"),
    ([63], "E"),
    ([60], "E"),
    ([59], "FX"),
    ([35], "FX"),
    ([34], "F"),
])
def test_ects(calculator, grades, expected):
    assert calculator.ects(grades) == expected


@pytest.mark.parametrize("grades,expected", [
    ([59], False),
    ([60], True),
    ([59, 60], False),
])
def test_is_passed(calculator, grades, expected):
    assert calculator.is_passed(grades) is expected


@pytest.mark.parametrize("method", ["average", "ects", "is_passed"])
def test_empty_grades_rejected_by_all_methods(calculator, method):
    with pytest.raises(ValueError):
        getattr(calculator, method)([])
