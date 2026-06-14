# Microsoft 365 / Teams App Package Template

This folder contains a **template** Microsoft Teams app manifest for demo packaging.

Replace before live deployment:

- `REPLACE_WITH_AZURE_BACKEND.azurewebsites.net`
- `REPLACE_WITH_ENTRA_APP_CLIENT_ID`
- `privacyUrl`, `termsOfUseUrl`, and `websiteUrl`
- Manifest `id` with a real GUID

Recommended live path:

1. Deploy backend to Azure App Service.
2. Verify `/health`, `/dashboard`, `/final`, and `/api/final/scorecard`.
3. Update `manifest.json` URLs.
4. Zip `manifest.json`, `color.png`, and `outline.png`.
5. Upload as a Teams app package in a developer tenant.
6. Add OpenAPI actions from `m365-agent/openapi/` in the Microsoft 365 Agents Toolkit project.

This template is included to make the Microsoft 365 surface concrete without requiring tenant credentials in the local hackathon package.
