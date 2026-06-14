from __future__ import annotations

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_microsoft_page_and_evidence_endpoint_work():
    page = client.get('/microsoft')
    assert page.status_code == 200
    assert 'Sentinel AI Microsoft Evidence Center' in page.text

    response = client.get('/api/microsoft/evidence?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['version'] == '0.8 Microsoft Readiness Edition'
    assert data['enterpriseAgentTrackFit']['notAChatbot'] is True
    assert data['workingDemoEvidence']['mainDemoCase']['caseId'] == 'BKG-10291'
    assert data['workingDemoEvidence']['mainDemoCase']['riskScore'] == 87


def test_tenant_readiness_hides_secret_values():
    response = client.get('/api/microsoft/tenant-readiness?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['mode'] == 'configuration-check-only'
    assert all(item['valueIsHidden'] is True for item in data['configuration'])
    assert all('secret' not in str(item).lower() or item['name'] == 'AZURE_CLIENT_SECRET' for item in data['configuration'])


def test_security_governance_and_final_go_no_go():
    security = client.get('/api/microsoft/security-governance?role=Manager')
    assert security.status_code == 200
    controls = [row['control'] for row in security.json()['controls']]
    assert 'Human approval' in controls
    assert 'Audit' in controls
    assert 'Responsible AI' in controls

    go = client.get('/api/microsoft/final-go-no-go?role=Manager')
    assert go.status_code == 200
    data = go.json()
    assert data['decision'] == 'GO'
    assert data['confidence'] >= 90


def test_full_demo_run_verifies_core_flow():
    response = client.post('/api/demo/full-run?role=Admin')
    assert response.status_code == 200
    data = response.json()
    assert data['demoStatus'] == 'PASS'
    assert data['monitoringCycle']['casesAnalyzed'] == 5
    assert data['monitoringCycle']['alertsGenerated'] == 2
    assert data['primaryCaseRemediationPreview']['before']['riskScore'] == 87
    assert data['primaryCaseRemediationPreview']['after']['riskScore'] == 35
    assert data['productionRealtimeSimulation']['wouldTriggerTeamsAlert'] is True
