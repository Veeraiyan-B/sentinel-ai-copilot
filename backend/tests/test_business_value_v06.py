from __future__ import annotations

from fastapi.testclient import TestClient

from main import app
from app.agents.data_collector_agent import DataCollectorAgent

client = TestClient(app)


def test_v06_analysis_contains_customer_value_fields() -> None:
    case = DataCollectorAgent().load_cases()[0].model_dump()
    response = client.post("/api/analyze-case?role=Manager&actor=test.manager@contoso.com", json=case)
    assert response.status_code == 200
    analysis = response.json()["analysis"]
    assert analysis["riskMovement"]["previousScore"] == 58
    assert analysis["riskMovement"]["currentScore"] == 87
    assert analysis["riskMovement"]["delta"] == 29
    assert "Third customer follow-up" in " ".join(analysis["riskMovement"]["whatChanged"])
    assert analysis["businessImpactSummary"]["revenueAtRisk"] == 850000
    assert analysis["ownerRecommendation"]["ownerRole"] == "Operations Manager"
    assert len(analysis["timeline"]) >= 3


def test_v06_dashboard_exposes_outcome_and_evaluation_summary() -> None:
    response = client.get("/api/dashboard-summary?role=Manager")
    assert response.status_code == 200
    payload = response.json()
    assert payload["outcomeMetrics"]["casesMonitored"] == 5
    assert payload["outcomeMetrics"]["revenueAtRiskINR"] >= 3000000
    assert payload["evaluationSummary"]["caseCount"] == 25
    assert payload["evaluationSummary"]["accuracyPercent"] >= 90


def test_v06_monitoring_cycle_returns_risk_movements_and_business_alerts() -> None:
    reset = client.post("/api/demo/reset-state?role=Admin&actor=test.admin@contoso.com")
    assert reset.status_code == 200
    response = client.post("/api/run-monitoring-cycle?role=Manager&actor=test.manager@contoso.com")
    assert response.status_code == 200
    payload = response.json()
    assert payload["alertsGenerated"] == 2
    assert len(payload["riskMovements"]) == 5
    ocean = next(alert for alert in payload["alerts"] if alert["caseId"] == "BKG-10291")
    assert ocean["riskDelta"] == 29
    assert ocean["businessImpact"]["revenueAtRisk"] == 850000
    assert ocean["ownerRecommendation"]["actionDue"] == "Within 2 hour(s)"


def test_v06_evaluation_endpoint() -> None:
    response = client.get("/api/evaluation/summary?role=Manager")
    assert response.status_code == 200
    payload = response.json()
    assert payload["caseCount"] == 25
    assert payload["accuracyPercent"] >= 90
    assert payload["falseNegatives"] == 0
