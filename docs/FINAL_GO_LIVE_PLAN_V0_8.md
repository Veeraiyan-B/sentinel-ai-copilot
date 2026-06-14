# Final Go-Live Plan - v0.8

## Phase 1 - Submission Freeze

1. Run root tests.
2. Run final smoke test.
3. Run validation script.
4. Confirm no secrets are committed.
5. Push public GitHub repository.
6. Add screenshots and demo video link.

## Phase 2 - Azure Backend

1. Deploy FastAPI backend to Azure App Service or Azure Container Apps.
2. Configure startup command.
3. Configure CORS for dashboard and M365 agent surface.
4. Validate `/health`, `/dashboard`, and `/api/submission/final-evidence`.

## Phase 3 - Microsoft 365 Agent Surface

1. Create Microsoft 365 Agents Toolkit project.
2. Import the OpenAPI action contract from `m365-agent/openapi/sentinel-ai-actions.openapi.json`.
3. Point the OpenAPI server to the Azure backend.
4. Add agent instructions from `m365-agent/instructions/sentinel-ai-agent-instructions.md`.
5. Test commands:
   - Show high-risk cases
   - Run Sentinel monitoring
   - Explain case BKG-10291
   - Preview Teams alert
   - Approve action

## Phase 4 - Microsoft Graph Pilot

1. Register Entra app.
2. Grant least-privilege delegated/application permissions for test mailbox.
3. Map Outlook follow-up emails to EnterpriseCase fields.
4. Use Graph webhook for event-driven mode.
5. Keep Graph delta query as 15-minute fallback.

## Phase 5 - Enterprise Controls

1. Replace role query parameter with Entra token validation.
2. Move secrets to Key Vault.
3. Move state/audit data to Cosmos DB or Azure SQL.
4. Add Azure Monitor/Application Insights telemetry.
5. Create operational dashboard for alerts, approvals, false positives, and escalations avoided.
