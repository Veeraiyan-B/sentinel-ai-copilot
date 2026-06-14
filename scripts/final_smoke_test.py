from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)
checks = []

def check(name: str, method: str, path: str, expected_status: int = 200, json_body: dict | None = None):
    
    if method.upper() in {'GET', 'DELETE'}:
        response = getattr(client, method.lower())(path)
    else:
        response = getattr(client, method.lower())(path, json=json_body)
    ok = response.status_code == expected_status
    payload = response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text[:120]
    checks.append({"name": name, "path": path, "status": response.status_code, "passed": ok})
    if not ok:
        raise AssertionError(f"{name} failed: {response.status_code} {payload}")
    return payload

check('health', 'GET', '/health')
readiness = check('final evidence', 'GET', '/api/submission/final-evidence?role=Manager')
check('security responsible ai', 'GET', '/api/security/responsible-ai?role=Manager')
check('go-live microsoft azure', 'GET', '/api/go-live/microsoft-azure?role=Manager')
check('reset state', 'POST', '/api/demo/reset-state?role=Admin')
cycle = check('monitoring cycle', 'POST', '/api/run-monitoring-cycle?role=Manager')
remediation = check('remediation preview', 'POST', '/api/remediation/preview?role=Manager', json_body={"caseId": "BKG-10291", "profile": "manager_recovery"})
event = check('realtime event simulation', 'POST', '/api/realtime/simulate-event?role=Manager', json_body={"caseId": "PRJ-20444", "eventType": "leadership_escalation"})

assert readiness['goNoGo'] == 'GO'
assert cycle['alertsGenerated'] == 2
assert remediation['before']['riskScore'] > remediation['after']['riskScore']
assert event['wouldTriggerTeamsAlert'] is True

summary = {
    "validatedAt": datetime.now(timezone.utc).isoformat(),
    "version": "0.8",
    "finalStatus": "PASS",
    "checks": checks,
    "coreEvidence": {
        "goNoGo": readiness['goNoGo'],
        "primaryCase": readiness['primaryDemoEvidence']['caseId'],
        "primaryRiskScore": readiness['primaryDemoEvidence']['riskScore'],
        "monitoringAlertsGenerated": cycle['alertsGenerated'],
        "remediationRiskReduction": remediation['businessOutcome']['riskReduction'],
        "realtimeSimulationTriggersTeamsAlert": event['wouldTriggerTeamsAlert'],
    },
}
report = ROOT / 'docs' / 'FINAL_VALIDATION_REPORT_V0_8.md'
report.write_text('# Final Validation Report - v0.8\n\n```json\n' + json.dumps(summary, indent=2) + '\n```\n')
print(json.dumps(summary, indent=2))
