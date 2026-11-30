"""Сквозной сценарий: проверка всех основных эндпоинтов приложения."""

import pytest


@pytest.mark.e2e
def test_grades_endpoint(client):
    """Эндпоинт оценок отвечает 200 и корректным JSON."""
    resp = client.get("/grades/")
    assert resp.status_code == 200
    assert "grades" in resp.get_json()


@pytest.mark.e2e
def test_students_endpoint(client):
    """Эндпоинт учеников отвечает 200 и корректным JSON."""
    resp = client.get("/students/")
    assert resp.status_code == 200
    assert "students" in resp.get_json()
