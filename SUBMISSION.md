# Sentinel AI - Final Submission Guide v0.8

## Final Project Name

Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations

## One-Line Pitch

Sentinel AI monitors Microsoft 365 and operational signals, detects escalation risk movement, explains what changed, triggers governed Teams action, and records audit evidence.

## Final Demo URLS

Local:

```text
http://127.0.0.1:8000/judge
http://127.0.0.1:8000/dashboard
http://127.0.0.1:8000/presentation
http://127.0.0.1:8000/docs
```

## Final Validation Commands

Run from repository root:

```bash
python -m pytest -q
python scripts/final_smoke_test.py
python scripts/validate_submission.py
```

Expected:

```text
All tests pass
final_smoke_test.py returns finalStatus PASS
validate_submission.py passes file evidence validation
```

## Final Demo Sequence

1. Open `/judge`.
2. Explain the problem: enterprise escalations start as scattered signals.
3. Open `/dashboard`.
4. Click reset state.
5. Run the 15-minute monitoring cycle.
6. Show `BKG-10291`: risk moved from 58 Medium to 87 High.
7. Show what changed: third follow-up, SLA window, no owner, ticket age.
8. Show business impact: Gold customer, INR 850,000 revenue at risk.
9. Preview Teams alert.
10. Approve reviewed action.
11. Show remediation preview and audit log.
12. Explain production path: Graph webhook + delta query fallback + Entra ID + Key Vault + Azure Monitor.

## Submission Positioning

Do not say Sentinel AI replaces Microsoft Copilot.

Say:

> Microsoft Copilot provides the platform and productivity layer. Sentinel AI extends Microsoft 365 into a specialized predictive escalation workflow with monitoring, risk movement, Teams action, human approval, and audit.

## What Is Implemented

- FastAPI backend
- Business dashboard
- Judge-ready presentation mode
- 15-minute near-real-time monitoring simulation
- Risk scoring, confidence, what-changed analysis, business impact, owner due time
- Teams Adaptive Card payload
- Human approval API
- Feedback API
- Audit logging
- Remediation preview
- Real-time Graph event simulation
- M365 OpenAPI action contract
- Azure deployment docs
- Synthetic evaluation data and tests

## Honest Production Limits

- Live Microsoft Graph mailbox connection requires tenant consent.
- Live Teams/M365 agent deployment requires tenant/app setup.
- Production Entra ID token validation, Key Vault binding, and Azure Monitor telemetry are documented but not live in the offline package.
- Local JSON data should become Cosmos DB or Azure SQL in production.
