from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_judge_page_loads():
    response = client.get('/judge')
    assert response.status_code == 200
    assert 'Judge Ready Mode' in response.text


def test_submission_readiness_has_microsoft_alignment():
    response = client.get('/api/submission/readiness?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['version'].startswith('0.8')
    areas = {item['area']: item['status'] for item in data['checklist']}
    assert areas['Microsoft 365 alignment'] == 'Ready'
    assert areas['Real-time story'] == 'Ready'
    assert areas['Security plan'] == 'Scaffolded'


def test_remediation_preview_reduces_risk_below_high_for_main_case():
    response = client.post(
        '/api/remediation/preview?role=Manager',
        json={'caseId': 'BKG-10291', 'profile': 'manager_recovery'},
    )
    assert response.status_code == 200
    data = response.json()
    assert data['before']['riskScore'] == 87
    assert data['before']['riskLevel'] == 'High'
    assert data['after']['riskScore'] < data['before']['riskScore']
    assert data['after']['riskLevel'] in {'Low', 'Medium'}
    assert data['businessOutcome']['escalationAvoidedCandidate'] is True


def test_realtime_customer_followup_simulation_can_trigger_alert():
    response = client.post(
        '/api/realtime/simulate-event?role=Manager',
        json={'caseId': 'PRJ-20444', 'eventType': 'customer_followup'},
    )
    assert response.status_code == 200
    data = response.json()
    assert data['mode'] == 'PRODUCTION_REAL_TIME_EVENT_SIMULATION'
    assert data['after']['riskScore'] > data['before']['riskScore']
    assert 'Microsoft Graph webhook' in data['graphFlow'][0]


def test_realtime_leadership_event_triggers_teams_alert():
    response = client.post(
        '/api/realtime/simulate-event?role=Manager',
        json={'caseId': 'PRJ-20444', 'eventType': 'leadership_escalation'},
    )
    assert response.status_code == 200
    data = response.json()
    assert data['wouldTriggerTeamsAlert'] is True
    assert data['action']['actionType'] == 'TEAMS_ALERT_CARD'
