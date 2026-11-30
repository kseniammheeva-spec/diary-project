"""Тестовые сценарии для функции is_pass."""

import pytest


def is_pass(grade: int) -> bool:
    """Проверить, сдал ли ученик (оценка >= 3).

    Args:
        grade: Оценка от 1 до 5.

    Returns:
        True, если оценка >= 3, иначе False.

    Raises:
        ValueError: Если оценка вне диапазона 1..5.
    """
    if not 1 <= grade <= 5:
        raise ValueError("Оценка должна быть от 1 до 5")
    return grade >= 3


# Параметризованные тесты: классы эквивалентности и граничные значения
@pytest.mark.parametrize(
    "grade, expected",
    [
        (1, False),  # невалидная оценка (не сдал)
        (2, False),  # граница несдачи
        (3, True),  # граница сдачи
        (4, True),  # валидная (сдал)
        (5, True),  # валидная (сдал)
    ],
)
def test_is_pass_valid(grade, expected):
    """Проверка валидных и граничных значений."""
    assert is_pass(grade) == expected


# Негативный тест: оценка вне диапазона
@pytest.mark.parametrize("grade", [0, -1, 6, 10])
def test_is_pass_invalid(grade):
    """Проверка невалидных значений (вне диапазона 1..5)."""
    with pytest.raises(ValueError, match="Оценка должна быть от 1 до 5"):
        is_pass(grade)
