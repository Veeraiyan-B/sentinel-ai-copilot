# Final Next Steps After v0.7

## P0 - Do before submission

1. Run tests locally.
2. Open `/judge` and rehearse the demo.
3. Open `/dashboard` and confirm the command-center view.
4. Push the repository to GitHub.
5. Update README screenshots.
6. Record a short demo video.
7. Submit GitHub link and video link.

## P1 - Strong Microsoft upgrade if time permits

1. Deploy backend to Azure App Service or Azure Container Apps.
2. Connect OpenAPI actions to a Microsoft 365 Agents Toolkit project.
3. Show the Teams Adaptive Card payload from the deployed backend.
4. Add Entra ID app registration and token validation.
5. Move secrets to Azure Key Vault.

## P2 - Production upgrade after hackathon

1. Replace local JSON files with Azure Cosmos DB or Azure SQL.
2. Add Microsoft Graph webhook subscription creation.
3. Add Graph delta-link storage.
4. Add Application Insights telemetry.
5. Integrate ERP/ticketing systems.
6. Add model calibration from real feedback.

## Final senior-lead recommendation

Do not keep adding unrelated features. The project is strongest when the demo is simple:

```text
Customer risk appears -> Sentinel AI detects it -> explains what changed -> shows business impact -> sends Teams action -> human approves -> risk is reduced -> audit proves governance.
```
