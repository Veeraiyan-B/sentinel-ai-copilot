from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_v08_final_evidence_is_submission_ready():
    response = client.get('/api/submission/final-evidence?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['version'].startswith('0.8')
    assert data['goNoGo'] == 'GO'
    assert data['primaryDemoEvidence']['caseId'] == 'BKG-10291'
    assert data['primaryDemoEvidence']['riskScore'] == 87
    assert data['primaryDemoEvidence']['riskMovement']['delta'] == 29
    assert 'Microsoft Graph change notifications/webhooks' in data['realTimePositioning']['production']


def test_v08_security_responsible_ai_controls_are_present():
    response = client.get('/api/security/responsible-ai?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert 'Microsoft Entra ID' in data['identity']['production']
    assert 'Azure Key Vault' in data['secrets']['production']
    assert any('Human approval' in item for item in data['responsibleAIControls'])
    assert 'CASE_ANALYZED' in data['auditEvents']


def test_v08_go_live_plan_has_microsoft_365_sequence():
    response = client.get('/api/go-live/microsoft-azure?role=Manager')
    assert response.status_code == 200
    data = response.json()
    names = [item['name'] for item in data['sequence']]
    assert 'Deploy backend to Azure' in names
    assert 'Create Microsoft 365 agent shell' in names
    assert 'Connect Graph pilot' in names
    assert any('Do not promise perfect prediction' in item for item in data['doNotDoBeforeSubmission'])
