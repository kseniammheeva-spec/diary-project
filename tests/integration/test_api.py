"""API-тесты для эндпоинта /grades/ (integration: роут + БД)."""

import pytest


@pytest.mark.integration
def test_get_grades_empty(client):
    """GET /grades/ возвращает пустой список."""
    response = client.get("/grades/")
    assert response.status_code == 200
    assert response.get_json() == {"grades": []}
