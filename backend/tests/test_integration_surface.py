from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_integrations_status():
    response = client.get("/api/integrations/status?role=Manager")
    assert response.status_code == 200
    data = response.json()
    assert "microsoft365Surface" in data
    assert "graphIntegration" in data


def test_graph_webhook_validation_token():
    response = client.post("/api/graph/webhook?validationToken=abc123")
    assert response.status_code == 200
    assert response.text == "abc123"


def test_graph_delta_sync_preview():
    response = client.post("/api/graph/delta-sync/preview?role=Manager")
    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "PRODUCTION_FALLBACK_DESIGN"
