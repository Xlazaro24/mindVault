# backend/tests/test_millora12_m07.py
from unittest.mock import MagicMock
from fastapi.testclient import TestClient
from sqlmodel import Session

from database import get_session

def test_health_check_success(client: TestClient):
    """Verifica que /health devuelve status 200 y database ok cuando la BBDD responde."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}

def test_health_check_db_failure(client: TestClient):
    """Verifica que /health devuelve status 503 si la BBDD falla."""
    mock_session = MagicMock(spec=Session)
    mock_session.exec.side_effect = Exception("DB connection error")

    def get_session_override_fail():
        yield mock_session

    from main import app

    app.dependency_overrides[get_session] = get_session_override_fail

    response = client.get("/health")
    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unreachable"}

    app.dependency_overrides.clear()