# backend/tests/test_notes.py
from fastapi.testclient import TestClient

def test_create_note(client: TestClient):
    response = client.post(
        "/api/notes",
        json={"title": "Nota Test", "content": "Contenido Test", "tag": "test"},
    )
    data = response.json()
    assert response.status_code == 200
    assert data["title"] == "Nota Test"
    assert data["content"] == "Contenido Test"
    assert data["tag"] == "test"
    assert "id" in data

def test_read_notes(client: TestClient):
    client.post(
        "/api/notes",
        json={"title": "Nota 1", "content": "Contenido 1", "tag": "general"},
    )
    client.post(
        "/api/notes",
        json={"title": "Nota 2", "content": "Contenido 2", "tag": "importante"},
    )

    response = client.get("/api/notes")
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 2
