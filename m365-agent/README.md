# Microsoft 365 Agent / Teams Integration Plan

This folder contains the practical plan for connecting Sentinel AI to Microsoft 365.

## Recommended hackathon path

Use Microsoft 365 Agents Toolkit in Visual Studio Code.

1. Install Visual Studio Code.
2. Install Microsoft 365 Agents Toolkit extension.
3. Create a new agent project.
4. Choose a Teams/Microsoft 365 agent template.
5. Add Sentinel AI backend APIs as actions using `openapi-sentinel.yaml`.
6. Add these commands/intents:
   - Show high-risk cases
   - Run Sentinel monitoring
   - Explain case BKG-10291
   - Show business value
   - Show evaluation summary
   - Preview Teams alert
   - Approve reviewed action
   - Mark escalation avoided
7. Test locally against `http://127.0.0.1:8000`.
8. For cloud demo, update API server URL to Azure App Service URL.

## Agent instructions

Use `sentinel-agent-instructions.md` as the system instructions for the agent.

## OpenAPI actions

Use `openapi-sentinel.yaml` as the action contract. Replace:

```text
https://YOUR-BACKEND.azurewebsites.net
```

with your deployed backend URL.

## Demo command examples

```text
Run Sentinel monitoring
Show top escalation risks
Explain why BKG-10291 moved from Medium to High
Show business impact and owner due time for BKG-10291
Preview the Teams alert for high-risk cases
Approve the reviewed response for BKG-10291
Mark BKG-10291 as escalation avoided
```

## Why this matters for Microsoft challenge

This proves Sentinel AI is not only a dashboard. It is an enterprise agent experience connected to Microsoft 365 surfaces, with customer-value outcomes instead of only a risk score.
