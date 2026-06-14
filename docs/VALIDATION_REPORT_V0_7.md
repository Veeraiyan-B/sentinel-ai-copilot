# Validation Report v0.7

## Automated tests

```text
32 passed
```

## Verified API smoke tests

```text
GET  /health                                      200
GET  /judge                                       200
GET  /dashboard                                   200
GET  /presentation                                200
GET  /api/submission/readiness?role=Manager       200
GET  /api/submission/microsoft-alignment?role=Manager 200
GET  /api/microsoft/challenge-alignment?role=Manager   200
POST /api/demo/reset-state?role=Admin             200
POST /api/run-monitoring-cycle?role=Manager       200
POST /api/remediation/preview?role=Manager        200
POST /api/realtime/simulate-event?role=Manager    200
```

## Business-flow validation

After resetting demo state and running the monitoring cycle:

```text
alertsGenerated: 2
```

Expected alert cases:

```text
BKG-10291 -> High Risk
SUP-77881 -> Critical Risk
```

## Remediation preview validation

For the primary case:

```text
Case: BKG-10291
Before: 87 High
After approved recovery preview: 35 Low
Expected risk reduction: 52 points
```

This validates the closed loop:

```text
Detect risk -> Human-approved action -> Expected risk reduction -> Escalation prevention candidate
```

## Production real-time simulation validation

For a real-time leadership escalation event:

```text
Case: PRJ-20444
Before: 8 Low
After simulated Graph event: 81 High
Teams alert triggered: true
```

This validates the production path story:

```text
Microsoft Graph event -> case context update -> risk recalculation -> threshold alert
```
