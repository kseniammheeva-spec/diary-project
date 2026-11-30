"""Unit-тесты для модуля students."""

import pytest

from students.models import Student


@pytest.mark.unit
def test_student_model():
    """Модель ученика корректно создается и хранит данные."""
    student = Student(1, "Иванов Иван", "7А")
    assert student.student_id == 1
    assert student.full_name == "Иванов Иван"
    assert student.class_name == "7А"
