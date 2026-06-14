# Sentinel AI v0.6 - Business Value Edition

v0.6 upgrades Sentinel AI from a risk-scoring demo into a customer-facing business-value workflow.

## Why this version matters

A customer or Microsoft judge does not only need a score. They need to know:

```text
What changed since the last scan?
Why does it matter?
What business impact is at risk?
Who should act?
By when?
Was the action approved, captured as feedback, and audited?
```

## New v0.6 capabilities

```text
Risk movement: previous score -> current score -> delta
What changed since last scan
Case timeline
Business impact summary
Revenue at risk
SLA risk level
Recommended owner role
Action due time
Customer update due time
Escalation path
Escalation-prevention candidate metric
Feedback loop
Synthetic evaluation dataset and accuracy endpoint
Improved Teams Adaptive Card content
Improved dashboard business-value presentation
```

## Main demo case

```text
Case: BKG-10291
Customer: OceanEdge Logistics
Previous risk: 58 Medium
Current risk: 87 High
Delta: +29
Confidence: 89%
Revenue at risk: INR 850,000
Recommended owner: Operations Manager
Action due: within 2 hours
Customer update due: within 2 hours
```

## What changed

```text
Third customer follow-up received in Outlook
SLA window reduced to 8 hours
Ticket remained without accountable owner
Ticket age crossed 48-hour threshold
```

## Microsoft challenge alignment

Sentinel AI is not a generic chatbot. It extends Microsoft 365 into a specialized enterprise workflow:

```text
Microsoft 365 Agents Toolkit / Teams surface
Microsoft Graph change notifications for production event trigger
Microsoft Graph delta query fallback
Azure AI Foundry / Azure OpenAI for explanation upgrades
Entra ID app roles for RBAC
Azure Key Vault for secrets
Azure Monitor/Application Insights for observability
Teams Adaptive Card for manager action
```

## Validation

Run:

```bash
cd backend
python -m pytest -q
```

Expected:

```text
18 passed
```

## Key endpoints

```text
GET  /api/dashboard-summary?role=Manager
GET  /api/business-value?role=Manager
GET  /api/evaluation/summary?role=Manager
POST /api/run-monitoring-cycle?role=Manager
GET  /api/alerts/preview?role=Manager
POST /api/actions/approve?role=Manager
POST /api/feedback?role=Manager
```
