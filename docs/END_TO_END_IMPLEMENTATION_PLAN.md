# End-to-End Implementation Plan

## Phase 0 - Baseline Validation

Status: complete.

Verified:

- Backend imports successfully.
- Unit tests pass.
- API endpoints respond with FastAPI TestClient.
- Fresh monitoring state generates 2 alerts.
- RBAC blocks unauthorized audit access.

## Phase 1 - Core Intelligence API

Build and freeze these modules:

1. Case data model
2. Data collector agent
3. Signal extraction agent
4. Rule-based risk scoring engine
5. Confidence calculation
6. Explanation agent
7. Action recommendation agent
8. Audit service

Success check:

```text
BKG-10291 -> 87 High, 89% confidence
SUP-77881 -> 90 Critical, 92% confidence
```

## Phase 2 - Near Real-Time Monitoring

Implement 15-minute scan logic.

Rules:

- Analyze latest cases.
- Compare current score with previous score.
- Alert only when crossing threshold.
- Avoid repeated alert spam.
- Store last score in state store.

Success check:

```text
After reset, monitoring cycle generates 2 alerts.
Second immediate run generates 0 duplicate alerts.
```

## Phase 3 - Demo Dashboard

Use `/demo` for hackathon storytelling.

Show:

- Total cases
- High/Critical risks
- Pending approvals
- Top risky cases
- Signals and recommendations
- Monitoring API output

## Phase 4 - Teams Alert

Current MVP prepares Teams Adaptive Card JSON.

Next production step:

- Send card through Teams bot, webhook, or Microsoft 365 agent action.
- Keep Approve, Assign Owner, View Details actions human controlled.

## Phase 5 - Microsoft 365 Integration

MVP uses sample data. Production path:

1. Register app in Microsoft Entra ID.
2. Add least-privilege Graph permissions.
3. Read Outlook signals via Graph.
4. Add Teams/SharePoint signals if available.
5. Add Graph change notifications for event-driven updates.
6. Add Graph delta query as fallback.

## Phase 6 - Enterprise Security

Implement:

- Entra ID auth
- App roles / groups
- Key Vault secrets
- Azure Monitor logs
- Audit dashboard
- Human approval controls

## Phase 7 - Submission Package

Required:

- Public GitHub repository
- README
- Architecture diagram
- Demo video
- Security and responsible AI notes
- Working local demo
- Microsoft 365 extension story
