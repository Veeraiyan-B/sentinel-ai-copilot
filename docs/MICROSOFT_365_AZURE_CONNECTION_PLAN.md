# Microsoft 365 and Azure Connection Plan

This is the step-by-step implementation path after backend and dashboard are working.

## Stage 0 - Current working MVP

Current status:

```text
Backend APIs working
Dashboard working
Risk engine working
15-minute monitoring cycle working
Teams Adaptive Card payload generated
Audit logs working
RBAC placeholder working
```

## Stage 1 - Microsoft 365 Agent surface

Goal:

```text
Manager can ask Sentinel AI from Teams/M365 and trigger backend actions.
```

Steps:

1. Install Microsoft 365 Agents Toolkit in VS Code.
2. Create a Teams/Microsoft 365 agent project.
3. Add Sentinel AI agent instructions.
4. Add OpenAPI action contract from `m365-agent/openapi/sentinel-ai-actions.openapi.json`.
5. Replace server URL with your backend URL.
6. Test commands:
   - Show high-risk cases
   - Run Sentinel monitoring
   - Preview Teams alerts
   - Approve action for BKG-10291

## Stage 2 - Azure backend deployment

Goal:

```text
FastAPI backend is publicly reachable by Teams/M365 and Graph webhook.
```

Steps:

1. Deploy backend to Azure App Service.
2. Open `/health`, `/dashboard`, `/docs`.
3. Configure app settings.
4. Enable Application Insights.
5. Configure Key Vault references for secrets.

## Stage 3 - Entra ID security

Goal:

```text
Replace demo role query parameter with real Entra ID roles.
```

Steps:

1. Create Microsoft Entra app registration.
2. Define app roles:
   - Admin
   - Manager
   - OperationsUser
   - ExecutiveViewer
   - Auditor
3. Assign users/groups.
4. Validate JWT token in FastAPI.
5. Read roles from token claims.
6. Remove trust in `?role=` query parameter.

## Stage 4 - Microsoft Graph live data

Goal:

```text
Use Outlook/Teams/SharePoint data instead of sample JSON.
```

Steps:

1. Start with read-only permissions.
2. Fetch relevant Outlook messages or mailbox folder messages.
3. Normalize messages into `EnterpriseCase` model.
4. Keep ERP/ticket data mocked initially.
5. Once stable, integrate ticket/ERP APIs.

## Stage 5 - Real-time production upgrade

Goal:

```text
Move from scheduled MVP to event-driven Graph webhooks.
```

Flow:

```text
Graph webhook event
  -> /api/graph/webhook
  -> enqueue/fetch changed data
  -> normalize case
  -> recalculate risk
  -> trigger Teams alert if High/Critical threshold crossed
```

Fallback:

```text
15-minute Graph delta sync
  -> recover missed events
  -> update risk state
```

## Stage 6 - Production data storage

Replace local JSON files with:

```text
Azure Cosmos DB or Azure SQL
```

Store:

- case state
- previous risk score
- alerts
- approvals
- feedback
- audit logs
- Graph delta links

## Stage 7 - Final hackathon demo story

Demo sequence:

1. Open dashboard.
2. Explain real problem.
3. Reset demo state.
4. Run 15-minute monitoring cycle.
5. Show two alerts generated.
6. Open high-risk case explanation.
7. Preview Teams Adaptive Card.
8. Approve action.
9. Show audit log.
10. Explain production Microsoft Graph + Azure path.
