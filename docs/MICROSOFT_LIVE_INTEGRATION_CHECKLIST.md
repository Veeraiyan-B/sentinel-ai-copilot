# Microsoft Live Integration Checklist

## P1 Azure backend

- [ ] Create Azure resource group.
- [ ] Deploy FastAPI backend to Azure App Service or Azure Container Apps.
- [ ] Verify `/health`, `/dashboard`, `/final`, and `/api/final/scorecard`.
- [ ] Configure CORS and environment variables.
- [ ] Add Azure Monitor/Application Insights.

## P2 Microsoft 365 agent shell

- [ ] Create project using Microsoft 365 Agents Toolkit.
- [ ] Import Sentinel AI OpenAPI actions.
- [ ] Update OpenAPI server URL to Azure backend.
- [ ] Add instructions from `m365-agent/sentinel-agent-instructions.md`.
- [ ] Test commands: show high-risk cases, run monitoring, approve action, show audit.

## P3 Teams package

- [ ] Update `m365-agent/appPackage/manifest.json` placeholders.
- [ ] Zip manifest and icons.
- [ ] Upload to test tenant.
- [ ] Verify dashboard static tab.

## P4 Microsoft Graph signal

- [ ] Register Entra app.
- [ ] Add least-privilege Graph permissions.
- [ ] Configure webhook URL `/api/graph/webhook`.
- [ ] Validate webhook token echo.
- [ ] Create subscription for test mailbox/folder.
- [ ] Send test follow-up email.
- [ ] Map message to EnterpriseCase and recalculate risk.
- [ ] Use delta query fallback to recover missed events.

## P5 Production hardening

- [ ] Replace local JSON with Cosmos DB or Azure SQL.
- [ ] Replace query role demo with Entra JWT validation.
- [ ] Move secrets to Azure Key Vault.
- [ ] Add alert fatigue controls and admin thresholds.
- [ ] Evaluate against historical customer escalations.
