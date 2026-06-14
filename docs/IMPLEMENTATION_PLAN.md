# Sentinel AI Implementation Plan

## Locked MVP

Build one use case first:

> Predict customer escalation risk from Microsoft 365 communication signals plus ERP/ticket/SLA operational signals.

## Step 1 - Data model

Define a normalized enterprise case:

```json
{
  "caseId": "BKG-10291",
  "customer": "OceanEdge Logistics",
  "customerTier": "Gold",
  "emailCount": 3,
  "sentiment": "negative",
  "lastResponseHours": 32,
  "ticketAgeHours": 56,
  "delayDays": 4,
  "slaBreachHours": 8,
  "ownerAssigned": false,
  "sourceSystems": ["Outlook", "ERP", "Ticketing"],
  "previousRiskScore": 58
}
```

## Step 2 - Rule-based scoring engine

Use deterministic rules first. This makes the demo explainable and testable.

| Signal | Weight |
|---|---:|
| Repeated customer follow-up | 15 |
| Negative customer sentiment | 17 |
| Escalated sentiment | 20 |
| Delay >= 3 days | 17 |
| Delay 1-2 days | 8 |
| No response >= 24 hours | 13 |
| Ticket open >= 48 hours | 12 |
| SLA breach <= 12 hours | 8 |
| No owner assigned | 5 |

Risk levels:

```text
0-39   Low
40-69  Medium
70-89  High
90-100 Critical
```

## Step 3 - Confidence score

Confidence is based on data completeness and number of source systems.

Example:

```text
Risk Score: 87
Confidence: 89%
```

Meaning:

- risk is high
- source evidence is strong
- not a promise of perfect prediction

## Step 4 - Near real-time scheduler

MVP mode:

```text
Every 15 minutes:
1. Load latest cases
2. Recalculate risk
3. Compare previous score
4. Trigger alert only if risk crosses 70 or becomes Critical
5. Write audit log
```

Production mode:

```text
Graph webhook event -> fetch context -> recalculate risk -> Teams alert
```

Fallback:

```text
Graph delta query -> sync missed changes -> recalculate risk
```

## Step 5 - Teams alert

Build Adaptive Card JSON with:

- customer
- case ID
- risk score
- risk level
- confidence
- signals
- recommended action
- approve/assign/view buttons

## Step 6 - RBAC

MVP roles:

```text
Admin
Manager
OperationsUser
ExecutiveViewer
Auditor
```

## Step 7 - Audit

Log:

```text
case analyzed
risk score changed
alert generated
monitoring cycle completed
approval action
```

## Step 8 - Microsoft integration upgrade

After MVP backend works:

1. connect Teams bot / M365 Agent frontend
2. add Microsoft Graph permissions
3. read Outlook mail/test messages
4. add Graph webhook endpoint
5. add delta query sync
6. secure with Entra ID and Key Vault

## Step 9 - Demo script

1. Show current operations dashboard.
2. Run 15-minute monitoring cycle.
3. Show BKG-10291 changed from Medium 58 to High 87.
4. Show Teams alert card.
5. Show score breakdown and confidence.
6. Show audit log.
7. Explain production upgrade path.
