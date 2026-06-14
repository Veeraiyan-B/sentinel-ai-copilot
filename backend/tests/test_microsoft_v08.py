from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_microsoft_page_loads() -> None:
    response = client.get('/microsoft')
    assert response.status_code == 200
    assert 'Microsoft Integration Readiness' in response.text
    assert 'v0.8' in response.text


def test_microsoft_integration_readiness_endpoint() -> None:
    response = client.get('/api/microsoft/integration-readiness?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['version'] == '0.8.0'
    assert data['goNoGo']['hackathonSubmission'] == 'GO'
    assert data['readinessScores']['mvpAssetReadiness'] >= 90
    assert 'Microsoft 365 Agents Toolkit / Microsoft 365 Copilot extensibility surface' in data['microsoftAlignment']


def test_microsoft_tenant_setup_plan_has_graph_and_key_vault() -> None:
    response = client.get('/api/microsoft/tenant-setup-plan?role=Manager')
    assert response.status_code == 200
    data = response.json()
    phases = ' '.join(phase['phase'] for phase in data['phases'])
    assert 'Azure App Registration' in phases
    assert 'Microsoft Graph Event Path' in phases
    assert 'Key Vault' in phases


def test_graph_subscription_template_contains_webhook_endpoint() -> None:
    response = client.get('/api/microsoft/graph-subscription-template?role=Manager&publicBaseUrl=https://sentinel-demo.azurewebsites.net')
    assert response.status_code == 200
    data = response.json()
    assert data['endpointToExpose'] == 'https://sentinel-demo.azurewebsites.net/api/graph/webhook'
    assert data['sampleSubscriptionPayload']['notificationUrl'].endswith('/api/graph/webhook')
    assert 'delta query' in ' '.join(data['processingFlow']).lower()


def test_microsoft_final_go_no_go() -> None:
    response = client.get('/api/microsoft/final-go-no-go?role=Manager')
    assert response.status_code == 200
    data = response.json()
    assert data['decision'] == 'GO'
    assert data['useForSubmission'] is True
    assert 'Risk movement: 58 Medium -> 87 High' in data['mustShowInDemo']
