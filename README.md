# Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations

**Tagline:** From Microsoft 365 Signals to Enterprise Foresight

Sentinel AI is a Microsoft 365 enterprise agent concept that detects customer escalation risk before it becomes a business failure. It is not a generic chatbot, not a PDF Q&A bot, and not a Copilot clone. It extends Microsoft 365 with a specialized predictive escalation workflow.

## What Sentinel AI solves

Enterprise escalations rarely happen suddenly. Signals usually appear first across Outlook, Teams, tickets, ERP status, SLA timers, and ownership gaps. Sentinel AI connects those signals and answers:

```text
Which case is risky now?
What changed since the last scan?
What is the business impact?
Who should act and by when?
Was the action approved and audited?
```

## Microsoft challenge fit

Sentinel AI is built for the **Enterprise Agents** track:

| Microsoft expectation | Sentinel AI evidence |
|---|---|
| Business-ready Microsoft 365 agent | M365 OpenAPI action contract, Teams-style Adaptive Card payload, dashboard and judge views |
| Enterprise scenario | Customer escalation and SLA breach prevention |
| Agent-based workflow | Collector, signal extraction, scoring, explanation, action, remediation, feedback, audit |
| Microsoft 365 integration path | Outlook/Teams/Graph-ready signal model, webhook scaffold, delta-sync fallback scaffold |
| Decision intelligence | Risk score, confidence, risk delta, what changed, business impact, owner due time |
| Workflow automation | Teams alert preview, human approval API, feedback and audit |
| Security and responsible AI | RBAC demo, audit log, human approval, Entra ID/Key Vault/Azure Monitor production plan |

## Current version

**v0.8 Microsoft Readiness Edition**

Key pages:

```text
/microsoft      Microsoft evidence center for judges
/judge          Judge demo control room
/dashboard      Business-value command center
/presentation   Story-first presentation page
/docs           FastAPI OpenAPI docs
```

Key APIs:

```text
GET  /api/microsoft/evidence?role=Manager
GET  /api/microsoft/tenant-readiness?role=Manager
GET  /api/microsoft/security-governance?role=Manager
GET  /api/microsoft/setup-steps?role=Manager
GET  /api/microsoft/final-go-no-go?role=Manager
GET  /api/microsoft/objection-handling?role=Manager
POST /api/demo/full-run?role=Admin
POST /api/run-monitoring-cycle?role=Manager
POST /api/remediation/preview?role=Manager
POST /api/realtime/simulate-event?role=Manager
```

## Run locally

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn main:app --reload
```

Windows PowerShell:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -q
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/microsoft
http://127.0.0.1:8000/dashboard
http://127.0.0.1:8000/docs
```

## Recommended 3-minute demo flow

1. Open `/microsoft`.
2. Click **Run full demo verification**.
3. Explain that the system reset state, ran the 15-minute scan, produced high/critical alerts, previewed remediation, and simulated a Graph event.
4. Open `/dashboard`.
5. Show case `BKG-10291` moved from `58 Medium` to `87 High`.
6. Show what changed: third follow-up, SLA window at 8 hours, no owner, ticket age over 48 hours.
7. Show business impact: Gold customer, revenue at risk, SLA breach risk.
8. Show Teams alert preview and human approval.
9. Show audit log.
10. Close with the Microsoft production path: Microsoft 365 Agents Toolkit, Graph webhooks, delta-query fallback, Entra ID, Key Vault, Azure Monitor.

## Real-time definition

Sentinel AI uses honest real-time language:

```text
MVP: near real-time 15-minute monitoring cycle
Production: Microsoft Graph webhook/change notifications
Fallback: Microsoft Graph delta query to recover missed changes
```

## Copilot positioning

Use this wording:

> Microsoft Copilot provides the platform and productivity layer. Sentinel AI extends Microsoft 365 into a specialized predictive escalation workflow that monitors signals, explains risk movement, triggers Teams action, keeps humans in control, and audits outcomes.

Avoid saying:

```text
Copilot cannot do this.
Perfect prediction is guaranteed.
Live tenant integration is complete without verification.
```

## Production upgrade path

For a production rollout, replace the sample data and local files with:

```text
Microsoft Graph Outlook/Teams integrations
Microsoft 365 Agents Toolkit shell
Microsoft Entra ID auth and app roles
Azure Key Vault secrets
Azure Monitor / Application Insights
Cosmos DB or Azure SQL for cases, alerts, audit, feedback
ERP/ticketing API integrations
```

## Honest limitations

The local package proves the core agent workflow with deterministic sample data. Live Microsoft Graph, Teams/M365 agent deployment, Entra token validation, Key Vault binding, and Azure telemetry require your Microsoft tenant and Azure subscription.

## Project structure

```text
backend/       FastAPI app, risk engine, services, tests, static demo pages
frontend/      Static dashboard/presentation assets
m365-agent/    OpenAPI action contract, agent instructions, Adaptive Card template
infra/         Azure deployment scaffolding and notes
docs/          Architecture, demo, security, Microsoft readiness, runbooks
presentation/ Pitch deck and demo runbook
```

## Final lead decision

**GO for submission.**

The project is strong because it proves proactive detection, explainable risk movement, governed Teams action, human approval, and Microsoft 365 production alignment.

---

## v0.8 Microsoft Final Submission Edition

v0.8 adds final judge/submission evidence on top of the v0.7 working agent flow.

### New final pages

- `/final` - final submission command center
- `/judge` - judge demo control room
- `/dashboard` - business value product dashboard
- `/presentation` - pitch/story mode
- `/docs` - API validation

### New final APIs

- `GET /api/final/scorecard?role=Manager`
- `GET /api/final/trust-center?role=Manager`
- `GET /api/final/live-integration-plan?role=Manager`
- `GET /api/final/demo-evidence?role=Manager`
- `GET /api/final/submission-pack?role=Manager`

### Final Microsoft positioning

Microsoft Copilot provides the productivity platform. Sentinel AI extends Microsoft 365 into a specialized predictive escalation workflow with monitoring, explainable risk scoring, Teams action, human approval, remediation preview, feedback, and audit evidence.

### Final demo command

```bash
cd backend
python -m pytest -q
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/final
http://127.0.0.1:8000/dashboard
```

### Final validation

```bash
python scripts/validate_submission.py
```

Expected:

```text
"passed": true
```
