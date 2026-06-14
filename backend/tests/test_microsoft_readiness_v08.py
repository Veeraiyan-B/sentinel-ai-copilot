from __future__ import annotations

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_final_scorecard_go_for_submission() -> None:
    res = client.get('/api/submission/final-scorecard?role=Manager')
    assert res.status_code == 200
    data = res.json()
    assert data['leadArchitectDecision'] == 'GO_FOR_SUBMISSION'
    assert data['overallScoreOutOf10'] >= 8
    assert any('Do not claim perfect prediction' in item for item in data['doNotOverclaim'])


def test_trust_controls_include_human_approval_and_entra_plan() -> None:
    res = client.get('/api/security/trust-controls?role=Manager')
    assert res.status_code == 200
    data = res.json()
    mvp_controls = {item['control'] for item in data['mvpControls']}
    prod_controls = {item['control'] for item in data['productionControls']}
    assert 'Human approval' in mvp_controls
    assert 'Audit logging' in mvp_controls
    assert 'Microsoft Entra ID' in prod_controls
    assert 'Azure Key Vault' in prod_controls


def test_live_integration_plan_has_azure_agent_graph_steps() -> None:
    res = client.get('/api/microsoft/live-integration-plan?role=Manager')
    assert res.status_code == 200
    data = res.json()
    names = [step['name'] for step in data['recommendedOrder']]
    assert 'Deploy backend to Azure' in names
    assert 'Create Entra app registration' in names
    assert 'Connect Microsoft 365 agent shell' in names
    assert 'Add webhook subscription + delta fallback' in names


def test_final_checklist_protects_submission_quality() -> None:
    res = client.get('/api/submission/final-checklist?role=Manager')
    assert res.status_code == 200
    data = res.json()
    items = [item['item'] for item in data['mustHaveBeforeSubmit']]
    assert 'Public GitHub repository' in items
    assert 'No secrets committed' in items
    assert 'Demo video' in items
