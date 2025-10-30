from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_status_message() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Binance backend is running"}


def test_health_check_returns_ok() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
