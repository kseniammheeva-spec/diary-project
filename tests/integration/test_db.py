"""Интеграционные тесты работы с БД grades."""

import pytest


@pytest.mark.integration
def test_grade_save_and_get(db):
    """Запись сохраняется в БД и читается оттуда."""
    db.execute("INSERT INTO grades (value) VALUES (?)", (5,))
    db.commit()

    row = db.execute("SELECT * FROM grades WHERE value = ?", (5,)).fetchone()
    assert row is not None
    assert row["value"] == 5


@pytest.mark.integration
def test_grade_update(db):
    """Обновление записи в БД."""
    db.execute("INSERT INTO grades (value) VALUES (?)", (3,))
    db.commit()

    db.execute("UPDATE grades SET value = ? WHERE id = 1", (4,))
    db.commit()

    row = db.execute("SELECT value FROM grades WHERE id = 1").fetchone()
    assert row["value"] == 4
