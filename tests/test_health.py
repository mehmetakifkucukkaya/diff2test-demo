"""Baseline tests used as style reference by diff2test."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_read_item_returns_id_and_query() -> None:
    response = client.get("/items/42?q=demo")
    assert response.status_code == 200
    assert response.json() == {"item_id": 42, "q": "demo"}
