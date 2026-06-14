# Next Implementation Steps

This is the end-to-end implementation sequence from backend to Microsoft 365 demo.

## Step 1: Run backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn main:app --reload
```

Verify:

```text
http://127.0.0.1:8000/health
http://127.0.0.1:8000/docs
```

## Step 2: Run frontend dashboard

```bash
cd frontend
python -m http.server 5173
```

Open:

```text
http://127.0.0.1:5173
```

Run this demo sequence:

1. Refresh Dashboard.
2. Reset Demo State.
3. Run 15-minute Monitoring Cycle.
4. Load Alerts Preview.
5. Approve Reviewed Action.

Expected monitoring result:

```text
2 alerts generated: BKG-10291 High, SUP-77881 Critical
```

## Step 3: Prepare Microsoft 365 agent shell

1. Install Microsoft 365 Agents Toolkit in Visual Studio Code.
2. Create a new agent project.
3. Add `m365-agent/openapi-sentinel.yaml` as action API.
4. Add `m365-agent/sentinel-agent-instructions.md` as instructions.
5. Connect commands to backend actions.

Demo prompts:

```text
Run Sentinel monitoring
Show high-risk cases
Explain BKG-10291
Preview Teams alert
Approve the reviewed action for BKG-10291
```

## Step 4: Deploy backend to Azure

Fastest path:

1. Create Azure App Service for Python 3.12 Linux.
2. Deploy `/backend`.
3. Startup command:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

4. Verify:

```text
https://YOUR-BACKEND.azurewebsites.net/health
```

## Step 5: Deploy frontend

1. Deploy `/frontend` to Azure Static Web Apps.
2. Update `frontend/config.js` to use deployed backend URL.
3. Verify dashboard loads production API.

## Step 6: Graph integration production path

MVP uses sample data. Production path:

1. Register app in Microsoft Entra ID.
2. Grant least-privilege Graph permissions.
3. Configure subscription webhook to `/api/graph/webhook`.
4. Store subscription and delta links.
5. Normalize Graph messages/events to `EnterpriseCase`.
6. Run risk engine and alert only on threshold crossing.

## Step 7: Security hardening

1. Replace query-role mock with Entra token claims.
2. Add Entra app roles: Admin, Manager, OperationsUser, ExecutiveViewer, Auditor.
3. Use Azure Key Vault for secrets.
4. Use managed identity from App Service.
5. Enable Application Insights.
6. Retain audit logs in durable storage.

## Step 8: Final demo video

Demo story:

"A customer escalation does not happen suddenly. Sentinel AI detects Outlook, ticket, ERP, and SLA signals every 15 minutes, predicts escalation risk, explains why, alerts the manager in Teams, and keeps human approval before customer action."
