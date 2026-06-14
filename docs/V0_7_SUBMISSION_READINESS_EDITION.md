# Sentinel AI v0.7 - Submission Readiness Edition

## Senior-lead objective

v0.6 made the product valuable by showing risk movement, business impact, owner due time, feedback, and evaluation.

v0.7 makes the project stronger for judging by proving the full enterprise loop:

```text
Detect risk -> Explain what changed -> Trigger Teams action -> Human approval -> Preview risk reduction -> Audit outcome
```

This is the core difference between a generic AI dashboard and a Microsoft 365 enterprise agent.

## New capabilities

### 1. Judge-ready mode

Open:

```text
/judge
```

This page is designed for the demo presenter. It shows the Microsoft challenge fit, runs the monitoring flow, previews remediation, and simulates a production Graph event.

### 2. Submission readiness API

```text
GET /api/submission/readiness?role=Manager
```

Returns a checklist for:

- enterprise problem
- Microsoft 365 alignment
- agent-based workflow
- real-time design
- decision intelligence
- workflow automation
- responsible AI
- security plan
- demo quality
- production upgrade path

### 3. Remediation preview

```text
POST /api/remediation/preview?role=Manager
```

Body:

```json
{
  "caseId": "BKG-10291",
  "profile": "manager_recovery"
}
```

Purpose:

```text
Show expected risk reduction after manager-approved action.
```

This answers a critical customer question:

> Does the agent only show risk, or does it help reduce risk?

### 4. Production real-time event simulation

```text
POST /api/realtime/simulate-event?role=Manager
```

Body:

```json
{
  "caseId": "PRJ-20444",
  "eventType": "leadership_escalation"
}
```

Purpose:

```text
Show how a Microsoft Graph event would update a case and trigger Teams action in production mode.
```

Supported event types:

```text
customer_followup
leadership_escalation
owner_assigned
customer_response_sent
```

## Final demo sequence

1. Open `/judge`.
2. Click `Readiness` to show Microsoft challenge alignment.
3. Click `Reset`.
4. Click `15-min scan`.
5. Explain BKG-10291 moving from 58 Medium to 87 High.
6. Click `Remediation preview`.
7. Show risk dropping below High after approved action.
8. Click `Graph event simulation`.
9. Explain production real-time upgrade using Graph webhook and delta fallback.
10. Open `/dashboard` for full business command center.

## Why v0.7 is stronger

v0.6 proved detection.

v0.7 proves prevention.

```text
A judge can now see the entire enterprise loop, not only the risk score.
```

## Current verified status

Run from `backend/`:

```bash
python -m pytest -q
```

Expected:

```text
All tests pass
```
