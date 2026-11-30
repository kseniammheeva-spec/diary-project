"""Общие фикстуры для всех тестов."""

import sqlite3

import pytest

from app import app as flask_app


@pytest.fixture
def app(tmp_path):
    """Тестовое приложение с временной БД."""
    # Настраиваем приложение
    flask_app.config.update(
        {
            "TESTING": True,
            "DATABASE_URL": str(
                tmp_path / "test.db"
            ),  # Подставляем путь к временной БД
        }
    )

    # Инициализируем схему БД (используем временный путь)
    conn = sqlite3.connect(flask_app.config["DATABASE_URL"])
    conn.executescript(
        """
        CREATE TABLE grades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            value INTEGER NOT NULL
        );
    """
    )
    conn.commit()
    conn.close()

    yield flask_app


@pytest.fixture
def client(app):
    """Тестовый клиент для HTTP-запросов."""
    return app.test_client()


@pytest.fixture
def db(app):
    """Соединение с тестовой БД для integration-тестов."""
    conn = sqlite3.connect(app.config["DATABASE_URL"])
    conn.row_factory = sqlite3.Row
    yield conn
    conn.close()
