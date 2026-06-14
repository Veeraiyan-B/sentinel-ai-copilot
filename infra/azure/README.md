# Azure Deployment Guide

Recommended hackathon deployment:

```text
FastAPI backend -> Azure App Service Linux
Secrets -> Azure Key Vault / App Service Key Vault references
Monitoring -> Application Insights
Identity -> Microsoft Entra ID app registration + managed identity
Frontend -> served by FastAPI at /dashboard or hosted as Azure Static Web Apps later
```

## Option A: Fastest App Service deployment

From repository root:

```bash
cd backend
az login
az group create --name rg-sentinel-ai --location eastus
az webapp up \
  --resource-group rg-sentinel-ai \
  --name sentinel-ai-<unique-name> \
  --runtime "PYTHON:3.12" \
  --sku B1 \
  --startup-file "gunicorn -w 2 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000"
```

Then open:

```text
https://sentinel-ai-<unique-name>.azurewebsites.net/dashboard
```

## Option B: Container deployment

```bash
cd backend
docker build -t sentinel-ai-backend:0.3.0 .
docker run -p 8000:8000 sentinel-ai-backend:0.3.0
```

Then push to Azure Container Registry and deploy to Azure App Service for Containers or Azure Container Apps.

## App settings to configure in Azure

```text
ENVIRONMENT=production
APP_VERSION=0.3.0
ALLOWED_ORIGINS=https://<your-teams-app-or-dashboard-domain>
AZURE_TENANT_ID=<tenant-id>
AZURE_CLIENT_ID=<app-registration-client-id>
AZURE_OPENAI_ENDPOINT=<optional>
AZURE_OPENAI_DEPLOYMENT=<optional>
```

Use Key Vault references for sensitive values, not plain app settings.

## Microsoft Graph production flow

```text
1. Register app in Microsoft Entra ID.
2. Add least-privilege Microsoft Graph permissions.
3. Configure redirect/auth as required by your agent or backend.
4. Create Graph subscription for Outlook mail or Teams-related resources.
5. Graph calls /api/graph/webhook when changes happen.
6. Backend fetches updated context and recalculates risk.
7. Delta-query fallback runs every 15 minutes to catch missed events.
```

## Production hardening checklist

- Replace query-string role checks with Entra token claims / app roles.
- Store secrets in Azure Key Vault.
- Enable Application Insights.
- Add database storage for state and audit logs.
- Add retry queue for Graph webhook processing.
- Use least-privilege Graph scopes.
- Add data retention and privacy controls.
