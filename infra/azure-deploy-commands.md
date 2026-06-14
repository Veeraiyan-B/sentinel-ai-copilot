# Azure CLI Deployment Commands

Use these commands as a guide. Replace names and region.

```bash
az login
az account set --subscription "<subscription-id>"

RESOURCE_GROUP="rg-sentinel-ai"
LOCATION="eastus"
BACKEND_APP="sentinel-ai-api-<unique>"
PLAN="asp-sentinel-ai"
FRONTEND_APP="sentinel-ai-frontend-<unique>"
KEYVAULT="kv-sentinel-ai-<unique>"

az group create --name $RESOURCE_GROUP --location $LOCATION

az keyvault create \
  --resource-group $RESOURCE_GROUP \
  --name $KEYVAULT \
  --location $LOCATION

az appservice plan create \
  --name $PLAN \
  --resource-group $RESOURCE_GROUP \
  --sku B1 \
  --is-linux

az webapp create \
  --resource-group $RESOURCE_GROUP \
  --plan $PLAN \
  --name $BACKEND_APP \
  --runtime "PYTHON:3.12"

az webapp config set \
  --resource-group $RESOURCE_GROUP \
  --name $BACKEND_APP \
  --startup-file "uvicorn main:app --host 0.0.0.0 --port 8000"

az webapp config appsettings set \
  --resource-group $RESOURCE_GROUP \
  --name $BACKEND_APP \
  --settings APP_ENV=prod SENTINEL_MODE=mock KEY_VAULT_URL="https://$KEYVAULT.vault.azure.net/"
```

For source deployment, use VS Code Azure extension or GitHub Actions. For container deployment, use `backend/Dockerfile`.

Static Web Apps can be created from the Azure Portal and connected to the GitHub repository. Use:

```text
app_location: /frontend
api_location: empty
output_location: /
```
