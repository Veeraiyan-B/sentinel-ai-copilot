# v0.8 Final Next Steps

## P0 - Do these before submission

1. Run tests.
2. Run `python scripts/validate_submission.py`.
3. Open `/judge`, `/dashboard`, and `/microsoft`.
4. Capture screenshots.
5. Push clean GitHub repository.
6. Record 3-minute demo video.
7. Submit with README, video, and architecture explanation.

## P1 - Do if Azure/M365 tenant is ready

1. Deploy backend to Azure App Service.
2. Update OpenAPI server URL to Azure URL.
3. Create Microsoft 365 Agents Toolkit shell.
4. Connect OpenAPI actions.
5. Configure Entra ID app roles.
6. Configure Key Vault references.
7. Create Graph webhook subscription for test mailbox.
8. Show live email event changing risk score.

## P2 - Do after hackathon

1. Replace local JSON with Cosmos DB or Azure SQL.
2. Add real ticketing/ERP connectors.
3. Add Application Insights telemetry dashboards.
4. Add model-assisted explanation with Azure AI Foundry or Azure OpenAI.
5. Add user feedback-based scoring calibration.
6. Add production evaluation dataset and monitoring.

## Senior lead warning

Do not sacrifice the stable deterministic MVP for an incomplete live integration. If tenant permissions are not ready, present live integration as a production-ready path and show the `/microsoft` readiness page.
