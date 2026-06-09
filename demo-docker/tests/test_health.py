from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_start():
    response = client.post("/start")
    assert response.status_code == 200
    assert response.json()["message"] == "检测已启动"


def test_state():
    response = client.get("/state")
    assert response.status_code == 200
    assert response.json()["running"] is True
