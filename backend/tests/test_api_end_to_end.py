from __future__ import annotations

from fastapi.testclient import TestClient

from main import app
from app.agents.data_collector_agent import DataCollectorAgent

client = TestClient(app)


def test_health_and_dashboard_summary() -> None:
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    dashboard = client.get("/api/dashboard-summary?role=Manager")
    assert dashboard.status_code == 200
    payload = dashboard.json()
    assert payload["totalCases"] == 5
    assert payload["riskCounts"]["High"] >= 1
    assert payload["pendingApprovals"] >= 1


def test_analyze_case_oceanedge_high_risk() -> None:
    case = DataCollectorAgent().load_cases()[0].model_dump()
    response = client.post("/api/analyze-case?role=Manager&actor=test.manager@contoso.com", json=case)
    assert response.status_code == 200
    analysis = response.json()["analysis"]
    assert analysis["caseId"] == "BKG-10291"
    assert analysis["riskScore"] == 87
    assert analysis["riskLevel"] == "High"
    assert analysis["confidence"] == 89
    assert analysis["humanApprovalRequired"] is True


def test_monitoring_cycle_after_reset_generates_threshold_alerts() -> None:
    reset = client.post("/api/demo/reset-state?role=Admin&actor=test.admin@contoso.com")
    assert reset.status_code == 200

    response = client.post("/api/run-monitoring-cycle?role=Manager&actor=test.manager@contoso.com")
    assert response.status_code == 200
    payload = response.json()
    assert payload["mode"] == "MVP_NEAR_REAL_TIME_15_MINUTE_SCAN"
    assert payload["casesAnalyzed"] == 5
    assert payload["alertsGenerated"] == 2
    alert_case_ids = {row["caseId"] for row in payload["alerts"]}
    assert {"BKG-10291", "SUP-77881"}.issubset(alert_case_ids)


def test_rbac_blocks_manager_from_audit_logs() -> None:
    forbidden = client.get("/api/audit-logs?role=Manager")
    assert forbidden.status_code == 403

    allowed = client.get("/api/audit-logs?role=Auditor&limit=10")
    assert allowed.status_code == 200


def test_human_approval_endpoint() -> None:
    response = client.post(
        "/api/actions/approve?role=Manager&actor=test.manager@contoso.com",
        json={"caseId": "BKG-10291", "decision": "approved", "notes": "Customer update reviewed."},
    )
    assert response.status_code == 200
    assert response.json()["humanApprovalRecorded"] is True


def test_dashboard_page_and_integration_status() -> None:
    page = client.get("/dashboard")
    assert page.status_code == 200
    assert "Sentinel AI - Predictive Escalation Agent" in page.text

    status = client.get("/api/integrations/status?role=Manager")
    assert status.status_code == 200
    payload = status.json()
    assert payload["graphIntegration"]["webhookEndpoint"] == "/api/graph/webhook"
    assert payload["azureReadiness"]["backend"].startswith("FastAPI")


def test_graph_webhook_validation_and_delta_preview() -> None:
    validation = client.post("/api/graph/webhook?validationToken=test-token-123", json={})
    assert validation.status_code == 200
    assert validation.text == "test-token-123"

    webhook = client.post("/api/graph/webhook", json={"value": [{"resource": "me/messages/1"}]})
    assert webhook.status_code == 200
    assert webhook.json()["accepted"] is True

    delta = client.post("/api/graph/delta-sync/preview?role=Manager")
    assert delta.status_code == 200
    assert delta.json()["mode"] == "PRODUCTION_FALLBACK_DESIGN"


def test_presentation_page_available() -> None:
    page = client.get("/presentation")
    assert page.status_code == 200
    assert "Sentinel AI Presentation Mode" in page.text
    assert "15-minute" in page.text
