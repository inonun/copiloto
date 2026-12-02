from fastapi.testclient import TestClient
from copiloto.main import app

client = TestClient(app)

def test_health_responde_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}