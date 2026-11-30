"""Unit-тесты функции is_pass."""

import pytest


def is_pass(grade: int) -> bool:
    """Сдал ли ученик (оценка >= 3)."""
    if not 1 <= grade <= 5:
        raise ValueError("Оценка должна быть от 1 до 5")
    return grade >= 3


@pytest.mark.unit
@pytest.mark.parametrize(
    "grade, expected",
    [
        (1, False),
        (2, False),
        (3, True),
        (4, True),
        (5, True),
    ],
)
def test_is_pass_valid(grade, expected):
    """Валидные и граничные значения."""
    assert is_pass(grade) == expected


@pytest.mark.unit
@pytest.mark.parametrize("grade", [0, -1, 6, 10])
def test_is_pass_invalid(grade):
    """Невалидные значения (вне 1..5)."""
    with pytest.raises(ValueError, match="Оценка должна быть от 1 до 5"):
        is_pass(grade)
