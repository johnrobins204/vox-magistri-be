from fastapi.testclient import TestClient

from app.factory import create_app
from tests.fixtures.session_helpers import AUTH, make_stub_service


def test_status_uses_real_probe_and_updates_model_loaded(monkeypatch):
    service = make_stub_service()
    monkeypatch.setattr(service, "probe_health", lambda: False)
    app = create_app(services={"inference": service, "session": None})

    with TestClient(app) as client:
        response = client.get("/api/v1/intel/status", headers=AUTH)

    assert response.status_code == 200
    assert response.json()["model_loaded"] is False


def test_status_probe_failure_stays_200_with_queue_metadata(monkeypatch):
    service = make_stub_service()
    monkeypatch.setattr(service, "probe_health", lambda: False)
    monkeypatch.setattr(service, "queue_position", lambda message_id: 3)
    monkeypatch.setattr(service, "estimate_wait", lambda message_id: 15.0)
    app = create_app(services={"inference": service, "session": None})

    with TestClient(app) as client:
        response = client.get("/api/v1/intel/status", headers=AUTH)

    assert response.status_code == 200
    assert response.json() == {
        "model_loaded": False,
        "queue_position": 3,
        "estimated_wait_seconds": 15.0,
    }


def test_status_probe_does_not_enter_ollama_lock(monkeypatch):
    service = make_stub_service()
    service._ollama_lock.acquire()
    try:
        monkeypatch.setattr(service, "probe_health", lambda: True)
        app = create_app(services={"inference": service, "session": None})
        with TestClient(app) as client:
            response = client.get("/api/v1/intel/status", headers=AUTH)
        assert response.status_code == 200
        assert response.json()["model_loaded"] is True
    finally:
        service._ollama_lock.release()
