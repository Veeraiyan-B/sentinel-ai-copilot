# Azure + Microsoft 365 Final Deployment Runbook

This runbook is the recommended path after the local MVP is stable.

## 1. Deploy backend to Azure

Use Azure App Service or Azure Container Apps.

Minimum verification:

```text
GET https://<app-name>.azurewebsites.net/health
GET https://<app-name>.azurewebsites.net/dashboard
GET https://<app-name>.azurewebsites.net/microsoft
GET https://<app-name>.azurewebsites.net/api/microsoft/integration-readiness?role=Manager
```

## 2. Create Microsoft Entra app registration

Create an app registration for Sentinel AI.

Recommended app roles:

```text
Admin
Manager
OperationsUser
ExecutiveViewer
Auditor
```

For MVP, role query parameters demonstrate the access pattern. Production should read Entra app roles or group claims from a validated token.

## 3. Store secrets in Key Vault

Use Azure Key Vault for:

```text
Graph client secret, if needed
Azure OpenAI API key
database connection string
ERP/ticket API tokens
client state secret for Graph webhook validation
```

Prefer managed identity for Azure-to-Azure access.

## 4. Connect Microsoft 365 Agents Toolkit

Use the files in:

```text
m365-agent/openapi/sentinel-ai-actions.openapi.json
m365-agent/instructions/sentinel-ai-agent-instructions.md
m365-agent/cards/sentinel-alert-card-template.json
```

Point the OpenAPI server URL to your Azure backend.

Recommended commands:

```text
Show high-risk cases
Run Sentinel monitoring
Explain case BKG-10291
Preview Teams alert
Approve action for BKG-10291
Show audit log
Show Microsoft readiness
```

## 5. Configure Microsoft Graph webhook

Expose:

```text
POST /api/graph/webhook
```

Create a Graph subscription for the demo mailbox Inbox messages. Use `/api/microsoft/graph-subscription-template` to generate the shape of the subscription payload.

Processing model:

```text
Graph notification
  -> fetch changed message context
  -> map message to EnterpriseCase
  -> recalculate risk
  -> send Teams alert only if threshold crossed
  -> write audit event
```

## 6. Keep delta-query fallback

Use Graph delta query every 15 minutes to recover missed events and avoid full rereads.

Fallback model:

```text
stored deltaLink
  -> Graph delta endpoint
  -> changed messages/events only
  -> risk recalculation
  -> threshold alert if needed
  -> store next deltaLink
```

## 7. Enable observability

Use Application Insights / Azure Monitor for:

```text
API latency
monitoring-cycle runs
alert count
approval count
feedback count
false-positive feedback
Graph webhook failures
risk-reduction preview events
```

## 8. Final proof screenshots

Capture:

```text
/judge
/dashboard
/microsoft
/api/microsoft/integration-readiness
Teams/M365 agent action if available
Azure App Service health page if deployed
```
