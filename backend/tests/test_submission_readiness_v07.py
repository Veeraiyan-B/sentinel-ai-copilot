from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_submission_static_page_loads():
    response = client.get('/submission')
    assert response.status_code == 200
    assert 'Submission Readiness' in response.text


def test_submission_readiness_score_is_strong():
    response = client.get('/api/submission/readiness?role=Manager')
    assert response.status_code == 200
    payload = response.json()
    assert payload['score'] >= 90
    assert payload['status'] == 'Submission-ready MVP'
    assert any(check['name'] == 'Microsoft 365 agent scaffold' and check['passed'] for check in payload['checks'])


def test_microsoft_alignment_contains_challenge_fit():
    response = client.get('/api/submission/microsoft-alignment?role=Manager')
    assert response.status_code == 200
    payload = response.json()
    requirements = {item['requirement'] for item in payload['challengeFit']}
    assert 'Enterprise scenario' in requirements
    assert 'Microsoft 365 integration' in requirements
    assert 'Security and responsible AI' in requirements
    assert payload['notACopilotClone'] is True


def test_judge_demo_has_expected_primary_case():
    response = client.get('/api/submission/judge-demo?role=Manager')
    assert response.status_code == 200
    payload = response.json()
    assert payload['expectedRunResult']['alertsGenerated'] == 2
    assert payload['mainCase']['caseId'] == 'BKG-10291'
    assert payload['mainCase']['riskMovement']['delta'] == 29
    assert payload['mainCase']['riskScore'] == 87
    assert 'teamsActionPreview' in payload


def test_next_strong_steps_are_actionable():
    response = client.get('/api/submission/next-strong-steps?role=Manager')
    assert response.status_code == 200
    payload = response.json()
    assert len(payload['immediateP0']) >= 3
    assert any('GitHub' in item['step'] or 'repository' in item['step'].lower() for item in payload['immediateP0'])
