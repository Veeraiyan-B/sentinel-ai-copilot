# Microsoft Submission Runbook - v0.8

## Step 1 - Validate locally

```bash
cd backend
python -m pytest -q
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/microsoft
http://127.0.0.1:8000/judge
http://127.0.0.1:8000/dashboard
```

## Step 2 - Record the 3-minute demo

Suggested story:

1. Problem: escalations do not happen suddenly.
2. Solution: Sentinel AI detects risk movement from scattered Microsoft 365 and operational signals.
3. Working flow: reset state -> 15-minute scan -> 2 alerts.
4. Explainability: risk delta, what changed, confidence, business impact.
5. Action: Teams card + owner + due time + approval.
6. Governance: audit log and responsible AI.
7. Microsoft path: M365 Agents Toolkit, Graph webhook, delta fallback, Entra ID, Key Vault, Azure Monitor.

## Step 3 - Push public GitHub repo

Minimum README evidence:

- Project summary
- Problem statement
- Why not generic Copilot/chatbot/RAG
- Architecture diagram
- Microsoft stack map
- Setup commands
- Demo video link
- Screenshots
- Security and responsible AI
- Production limitations

## Step 4 - Optional Azure deployment

Deploy backend to Azure App Service or Azure Container Apps. Then update:

- `m365-agent/openapi/sentinel-ai-actions.openapi.json`
- `m365-agent/openapi-sentinel.yaml`

Replace local server URL with the Azure HTTPS URL.

## Step 5 - Optional M365 agent shell

Use Microsoft 365 Agents Toolkit in VS Code.

Agent commands to support:

- Show high-risk cases
- Run Sentinel monitoring
- Explain case BKG-10291
- Preview Teams alert
- Approve action for BKG-10291
- Show Microsoft readiness

## Final submission wording

> Sentinel AI is a Microsoft 365 enterprise agent that turns scattered communication and operational signals into proactive, explainable escalation intelligence. It monitors risk every 15 minutes in MVP, upgrades to Graph webhooks in production, triggers Teams action, keeps humans in control, and records audit evidence.
