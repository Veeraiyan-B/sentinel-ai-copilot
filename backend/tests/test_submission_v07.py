from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_submission_readiness_endpoint_is_go():
    response = client.get('/api/submission/readiness?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['version'].startswith('0.8')
    assert data['goNoGo'] == 'GO'
    assert data['readinessScore'] >= 80
    areas = {item['area'] for item in data['items']}
    assert 'Microsoft 365 integration story' in areas
    assert 'Security, governance, and responsible AI' in areas


def test_microsoft_alignment_endpoint_has_safe_copilot_positioning():
    response = client.get('/api/microsoft/challenge-alignment?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert 'does not replace Microsoft Copilot' in data['positioning']
    assert any('Microsoft Copilot provides the platform' in item for item in data['sayInstead'])
    assert len(data['challengeMapping']) >= 6


def test_final_demo_script_contains_main_case_and_timing():
    response = client.get('/api/demo/final-script?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['targetLengthMinutes'] == 3
    assert 'OceanEdge Logistics' in data['mainCaseScript']
    assert len(data['beats']) >= 6


def test_submission_page_loads():
    response = client.get('/submission')
    assert response.status_code == 200
    assert 'Sentinel AI Submission Readiness' in response.text
