# Sentinel AI — Beginner Deployment Guide (Windows)

This takes you from code on your laptop to a live service on Azure, then to a
Copilot/Teams agent. Do the phases in order. Copy-paste the commands exactly,
replacing only the values in ANGLE BRACKETS.

A note on the two clouds:
- **Azure** hosts your code (you have this).
- **Microsoft 365** is where the Copilot/Teams agent lives (Phase 3 needs an
  M365 tenant where you are admin — a free Microsoft 365 Developer tenant).

---

## Phase 0 — Install tools (once)

Open PowerShell and install:

1. Python 3.12 — https://www.python.org/downloads/ (tick "Add Python to PATH")
2. Git — https://git-scm.com/download/win
3. Azure CLI — https://aka.ms/installazurecliwindows
4. VS Code — https://code.visualstudio.com/

Check they work:

    python --version
    git --version
    az --version

Sign in to Azure:

    az login

A browser opens; log in with your Azure account.

---

## Phase 1 — Create the database (Cosmos DB)

Pick names (lowercase, globally unique). Run in PowerShell:

    az group create --name sentinel-rg --location eastus

    az cosmosdb create --name <your-cosmos-name> --resource-group sentinel-rg --kind GlobalDocumentDB --default-consistency-level Session --enable-free-tier true

This takes ~5 minutes. Then get your two values:

    az cosmosdb show --name <your-cosmos-name> --resource-group sentinel-rg --query documentEndpoint -o tsv
    az cosmosdb keys list --name <your-cosmos-name> --resource-group sentinel-rg --query primaryMasterKey -o tsv

Save the endpoint (that's COSMOS_URL) and the key (that's COSMOS_KEY). Treat
the key like a password.

---

## Phase 2 — Deploy the backend (get your URL)

From the project folder in PowerShell:

    cd <path-to>\sentinel-ai\backend

Create the App Service (free tier):

    az appservice plan create --name sentinel-plan --resource-group sentinel-rg --sku F1 --is-linux

    az webapp create --resource-group sentinel-rg --plan sentinel-plan --name <your-app-name> --runtime "PYTHON:3.12"

Your URL will be: `https://<your-app-name>.azurewebsites.net`

Tell Azure how to start the app:

    az webapp config set --resource-group sentinel-rg --name <your-app-name> --startup-file "gunicorn -w 2 -k uvicorn.workers.UvicornWorker main:app"

Set your configuration (this is your .env, in Azure). Run each line, filling values:

    az webapp config appsettings set --resource-group sentinel-rg --name <your-app-name> --settings ^
      SENTINEL_MODE=mock ^
      STORAGE_BACKEND=cosmos ^
      COSMOS_URL=<your-cosmos-url> ^
      COSMOS_KEY=<your-cosmos-key> ^
      COSMOS_DATABASE=sentinel-ai ^
      ALLOWED_ORIGINS=*

(Start in mock mode to confirm the deploy works, then switch to live in Phase 3.)

Deploy the code:

    az webapp up --resource-group sentinel-rg --name <your-app-name> --runtime "PYTHON:3.12"

Test it in your browser:

    https://<your-app-name>.azurewebsites.net/health

You should see: `{"status":"ok",...}`. **You now have your public URL.**

---

## Phase 3 — Turn on the real Microsoft connection

### 3a. Fill in the Entra values you collected

    az webapp config appsettings set --resource-group sentinel-rg --name <your-app-name> --settings ^
      SENTINEL_MODE=live ^
      MICROSOFT_TENANT_ID=<tenant-id> ^
      MICROSOFT_CLIENT_ID=<client-id> ^
      MICROSOFT_CLIENT_SECRET=<client-secret> ^
      GRAPH_WEBHOOK_NOTIFICATION_URL=https://<your-app-name>.azurewebsites.net/api/graph/webhook ^
      GRAPH_SUBSCRIPTION_RESOURCE="users/<mailbox>/mailFolders('Inbox')/messages"

The app restarts automatically. Check mode:

    https://<your-app-name>.azurewebsites.net/api/config/mode?role=Manager

Look for `"liveReady": true`.

### 3b. Register the email webhook

Use PowerShell (or any REST tool):

    Invoke-RestMethod -Method Post -Uri "https://<your-app-name>.azurewebsites.net/api/graph/subscription?role=Admin"

You should get a subscription object with an id. Save the id.

### 3c. Test it

Send an email with an urgent/escalation tone to the monitored mailbox. Within
a moment, check the audit endpoint or dashboard — the case should appear with a
risk score and an alert if it crossed the threshold.

### 3d. Keep the subscription alive

Graph subscriptions expire (~2-3 days). Renew on a timer:

    Invoke-RestMethod -Method Post -Uri "https://<your-app-name>.azurewebsites.net/api/graph/subscription/renew?subscriptionId=<sub-id>&role=Admin"

(In production, schedule this every 24h — e.g. Azure Logic App timer or a cron.)

---

## Phase 4 — The Copilot / Teams agent

**Prerequisite:** an M365 tenant where you are admin. If you don't have one, get
a free Microsoft 365 Developer tenant:
https://developer.microsoft.com/microsoft-365/dev-program

Then:

1. Install the **Microsoft 365 Agents Toolkit** extension in VS Code.
2. Open the `m365-agent` folder from this project.
3. In `m365-agent/openapi/sentinel-ai-actions.openapi.json`, set the server URL
   to `https://<your-app-name>.azurewebsites.net`.
4. In the Agents Toolkit, sign in with your M365 dev tenant account.
5. Click **Provision** then **Publish to your org** (or sideload to test yourself
   first). The toolkit packages the manifest + declarative agent + OpenAPI actions.
6. Open Teams / Copilot in that tenant, find "Sentinel AI", and ask it about
   at-risk cases.

---

## If something breaks

- See live logs: `az webapp log tail --resource-group sentinel-rg --name <your-app-name>`
- Wrong mode? Re-check appsettings: `az webapp config appsettings list --resource-group sentinel-rg --name <your-app-name>`
- Webhook silent? The subscription likely expired — renew it (3d).
- 401 from your API in live mode? Callers must send a real Entra Bearer token.

---

## Money / safety notes

- App Service **F1** and Cosmos **free tier** cost nothing. Watch the Azure
  Cost screen so your $200 credit lasts.
- Never commit `.env` or secrets to Git (already in `.gitignore`).
- For real production, move secrets into Azure Key Vault and restrict
  `ALLOWED_ORIGINS` to your real frontend domain.
