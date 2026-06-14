# Final Validation Report - v0.8

```json
{
  "validatedAt": "2026-06-13T06:21:26.093945+00:00",
  "version": "0.8",
  "finalStatus": "PASS",
  "checks": [
    {
      "name": "health",
      "path": "/health",
      "status": 200,
      "passed": true
    },
    {
      "name": "final evidence",
      "path": "/api/submission/final-evidence?role=Manager",
      "status": 200,
      "passed": true
    },
    {
      "name": "security responsible ai",
      "path": "/api/security/responsible-ai?role=Manager",
      "status": 200,
      "passed": true
    },
    {
      "name": "go-live microsoft azure",
      "path": "/api/go-live/microsoft-azure?role=Manager",
      "status": 200,
      "passed": true
    },
    {
      "name": "reset state",
      "path": "/api/demo/reset-state?role=Admin",
      "status": 200,
      "passed": true
    },
    {
      "name": "monitoring cycle",
      "path": "/api/run-monitoring-cycle?role=Manager",
      "status": 200,
      "passed": true
    },
    {
      "name": "remediation preview",
      "path": "/api/remediation/preview?role=Manager",
      "status": 200,
      "passed": true
    },
    {
      "name": "realtime event simulation",
      "path": "/api/realtime/simulate-event?role=Manager",
      "status": 200,
      "passed": true
    }
  ],
  "coreEvidence": {
    "goNoGo": "GO",
    "primaryCase": "BKG-10291",
    "primaryRiskScore": 87,
    "monitoringAlertsGenerated": 2,
    "remediationRiskReduction": 52,
    "realtimeSimulationTriggersTeamsAlert": true
  }
}
```
