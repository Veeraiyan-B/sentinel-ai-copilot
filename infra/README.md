# Azure Deployment Guide

This guide gives the practical Azure path for Sentinel AI.

## Target Azure architecture

```text
Azure Static Web Apps     -> frontend dashboard
Azure App Service         -> FastAPI backend
Azure Key Vault           -> secrets
Microsoft Entra ID        -> authentication and app roles
Azure Monitor/App Insights-> logs and observability
Microsoft Graph           -> Outlook/Teams/SharePoint signal source
Microsoft Teams/M365 Agent-> user-facing agent surface
```

## Phase A: Local validation

```bash
cd sentinel-ai
python -m pytest -q backend/tests
uvicorn backend.main:app --reload --app-dir backend
cd frontend
python -m http.server 5173
```

## Phase B: Deploy backend to Azure App Service

Fastest option: deploy the backend folder as a Python web app or use the Dockerfile.

Recommended App Service startup command:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Important App Settings:

```text
APP_ENV=prod
SENTINEL_MODE=mock-or-graph
MICROSOFT_TENANT_ID=<tenant-id>
MICROSOFT_CLIENT_ID=<app-client-id>
KEY_VAULT_URL=https://<vault-name>.vault.azure.net/
APPLICATIONINSIGHTS_CONNECTION_STRING=<connection-string>
```

## Phase C: Deploy frontend to Azure Static Web Apps

Deploy `/frontend` as a static app. There is no build step.

After backend is deployed, update:

```text
frontend/config.js
```

to use your Azure backend URL.

## Phase D: Add Microsoft 365 Agent shell

Use Microsoft 365 Agents Toolkit in VS Code.

1. Create new agent project.
2. Add OpenAPI action from `m365-agent/openapi-sentinel.yaml`.
3. Replace server URL with Azure backend.
4. Add `sentinel-agent-instructions.md` as instructions.
5. Test commands in Teams/M365 Copilot.

## Phase E: Microsoft Graph production connection

MVP uses sample data. Production connection requires:

1. App registration in Microsoft Entra ID.
2. Least-privilege Graph permissions.
3. Webhook endpoint: `/api/graph/webhook`.
4. Delta-query fallback endpoint: `/api/graph/delta-sync/preview`.
5. Mapping Outlook/Teams/ERP updates to `EnterpriseCase`.

## Phase F: Security hardening

1. Replace role query parameters with Entra ID claims.
2. Store secrets in Azure Key Vault.
3. Enable managed identity for backend.
4. Enable Application Insights.
5. Add audit retention policy.
6. Add rate limiting and input validation.
