# Live Microsoft Integration Runbook

This document explains the live Microsoft setup that requires the user's tenant and Azure credentials.

## Current verified MVP

- Local FastAPI backend
- Dashboard
- Business-value risk engine
- 15-minute monitoring cycle
- Teams Adaptive Card JSON payload
- Microsoft 365 OpenAPI action contract
- Graph webhook scaffold
- Graph delta-sync fallback scaffold
- RBAC placeholder and audit logging

## What requires tenant access

The following cannot be completed in a generic local environment:

- Microsoft 365 Agents Toolkit deployment
- Microsoft Graph application permissions
- Actual Graph webhook subscription
- Entra ID app registration and role assignment
- Azure App Service deployment
- Azure Key Vault binding
- Application Insights telemetry

## Step 1 - Deploy backend to Azure

Use `infra/azure-deploy-commands.md`.

After deployment, verify:

```text
https://<app-name>.azurewebsites.net/health
https://<app-name>.azurewebsites.net/dashboard
https://<app-name>.azurewebsites.net/docs
```

## Step 2 - Configure Microsoft 365 agent shell

Use Microsoft 365 Agents Toolkit.

Files to reuse:

```text
m365-agent/openapi-sentinel.yaml
m365-agent/sentinel-agent-instructions.md
m365-agent/adaptive-card-alert.json
```

Update the OpenAPI server URL from local backend to Azure backend.

## Step 3 - Configure Graph application

Recommended production permissions should follow least privilege.

Possible starting scope for pilot:

- Mail.Read for selected test mailbox or application access policy
- Teams/channel notification path depending on chosen Teams integration

Do not request broad tenant-wide permissions for the demo unless absolutely required.

## Step 4 - Create Graph change notification

Production event flow:

```text
New Outlook mail arrives
Microsoft Graph webhook calls /api/graph/webhook
Backend resolves changed message or thread
Backend updates case context
Risk recalculates
Teams alert is generated if threshold crossed
Audit log is written
```

## Step 5 - Configure delta fallback

Production fallback flow:

```text
Every 15 minutes
Use stored deltaLink
Fetch changed messages only
Normalize to enterprise case context
Recalculate risk
Trigger threshold alerts
Store next deltaLink
```

## Step 6 - Security hardening

Before production:

- validate Entra ID JWT in backend
- map Entra app roles to Sentinel roles
- store secrets in Key Vault
- use managed identity where possible
- move audit log to durable database
- enable Application Insights
- define retention and privacy policy

## Demo-safe statement

Use this wording:

"The MVP proves the agent workflow with deterministic enterprise data. Live Microsoft 365 integration is scaffolded and designed for Graph webhooks and delta-query fallback, and can be enabled inside a tenant with the included OpenAPI action contract and deployment runbook."
