# Final next steps after v0.7

## P0 - Must complete before submission

1. Run tests locally: `python -m pytest -q`.
2. Open `/submission`, `/presentation`, and `/dashboard`.
3. Confirm reset state -> run monitoring cycle -> 2 alerts generated.
4. Push repository to public GitHub.
5. Add screenshots from `/submission` and `/dashboard` to README.
6. Record 3-minute demo video using the script in `/api/demo/final-script`.
7. In the README, clearly separate MVP mode from production mode.

## P1 - Strong if time allows

1. Deploy backend to Azure App Service.
2. Replace OpenAPI server URL with the Azure URL.
3. Create a Microsoft 365 Agents Toolkit/Copilot Studio agent and attach the OpenAPI actions.
4. Show one live action calling the backend from the agent.

## P2 - Production upgrades after hackathon

1. Microsoft Graph webhook subscriptions.
2. Graph delta sync with stored delta links.
3. Entra ID app roles and token validation.
4. Azure Key Vault and Managed Identity.
5. Cosmos DB/Azure SQL storage.
6. Azure Monitor/Application Insights.
7. Historical case evaluation with real customer data.
