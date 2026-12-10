# backend/tests/test_tasks.py
from fastapi.testclient import TestClient

def test_create_task(client: TestClient):
    response = client.post(
        "/api/tasks",
        json={"title": "Tasca Test", "done": False},
    )
    data = response.json()
    assert response.status_code == 200
    assert data["title"] == "Tasca Test"
    assert data["done"] is False
    assert "id" in data

def test_read_tasks(client: TestClient):
    client.post("/api/tasks", json={"title": "Tasca 1", "done": False})
    client.post("/api/tasks", json={"title": "Tasca 2", "done": True})

    response = client.get("/api/tasks")
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 2