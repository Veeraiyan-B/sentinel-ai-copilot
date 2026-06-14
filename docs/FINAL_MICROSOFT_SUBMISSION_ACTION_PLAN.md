
# Final Microsoft Submission Action Plan

## P0 - Submit-ready actions

1. Run `python -m pytest -q` from `backend/`.
2. Run the app and open `/final`, `/dashboard`, and `/presentation`.
3. Capture screenshots of:
   - `/final`
   - `/dashboard`
   - risk movement for BKG-10291
   - Teams alert preview
   - remediation preview
   - governance scorecard
4. Push the clean repository to GitHub.
5. Add demo video link to README.
6. Confirm no real customer data, private tenant data, or secrets are committed.

## P1 - Strong if time allows

1. Deploy backend to Azure App Service or Azure Container Apps.
2. Update OpenAPI server URL to the Azure backend.
3. Create a Microsoft 365 Agents Toolkit project and import Sentinel instructions/actions.
4. Sideload the agent in a test tenant and record the agent calling Sentinel APIs.

## P2 - Production roadmap

1. Microsoft Graph mailbox webhook with delta fallback.
2. Entra ID JWT validation and app roles.
3. Key Vault + managed identity.
4. Cosmos DB/Azure SQL for cases/audit/state.
5. Azure Monitor/Application Insights telemetry.
