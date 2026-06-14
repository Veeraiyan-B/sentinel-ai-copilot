from __future__ import annotations

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_final_page_available() -> None:
    response = client.get("/final")
    assert response.status_code == 200
    assert "Final Submission Command Center" in response.text


def test_final_scorecard_is_go() -> None:
    response = client.get("/api/final/scorecard?role=Manager")
    assert response.status_code == 200
    data = response.json()
    assert data["goNoGo"] == "GO"
    assert data["overallReadiness"] >= 9
    assert any("Microsoft Copilot provides" in item for item in data["mustSay"])


def test_final_trust_center_discloses_limits() -> None:
    response = client.get("/api/final/trust-center?role=Manager")
    assert response.status_code == 200
    data = response.json()
    assert data["responsibleAI"]["externalActionRequiresApproval"] is True
    assert len(data["honestProductionGaps"]) >= 3


def test_final_demo_evidence_primary_case() -> None:
    response = client.get("/api/final/demo-evidence?role=Manager")
    assert response.status_code == 200
    data = response.json()
    assert data["expectedMonitoringResult"]["alertsGenerated"] == 2
    assert data["primaryCase"]["caseId"] == "BKG-10291"
    assert data["primaryCase"]["currentRiskScore"] == 87
    assert data["remediationPreview"]["riskReducedBy"] > 0


def test_final_submission_pack_ready() -> None:
    response = client.get("/api/final/submission-pack?role=Manager")
    assert response.status_code == 200
    data = response.json()
    assert data["ready"] is True
    assert data["missing"] == []
