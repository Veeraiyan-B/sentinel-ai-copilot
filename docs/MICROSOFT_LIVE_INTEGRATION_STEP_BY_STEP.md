# Microsoft Live Integration Step-by-Step

This is the practical path to turn Sentinel AI from a deterministic hackathon MVP into a live Microsoft 365 demo.

## Step 1 - Deploy backend to Azure

Use Azure App Service or Azure Container Apps. Microsoft Graph webhooks require a public HTTPS endpoint.

Verification:

```text
GET https://<app>.azurewebsites.net/health
GET https://<app>.azurewebsites.net/dashboard
GET https://<app>.azurewebsites.net/api/submission/final-scorecard?role=Manager
```

## Step 2 - Create Microsoft Entra app registration

Create an app registration for Graph access and future API auth. Use least-privilege scopes for the demo.

Candidate scopes:

```text
User.Read
Mail.Read or Mail.ReadBasic
offline_access only if using delegated refresh-token flow
Chat.Read / ChannelMessage.Read.All only if Teams message analysis is included
```

Verification:

```text
Tenant ID, Client ID, and secret/certificate are stored outside code.
Admin consent status is documented.
```

## Step 3 - Connect Microsoft 365 agent shell

Use Microsoft 365 Agents Toolkit or Copilot Studio action flow. Import the OpenAPI contract from:

```text
m365-agent/openapi/sentinel-ai-actions.openapi.json
```

Recommended commands:

```text
Show high-risk cases
Run Sentinel monitoring
Explain case BKG-10291
Preview remediation for BKG-10291
Show audit status
Show final readiness scorecard
```

Verification:

```text
Agent can call Sentinel AI API actions successfully.
```

## Step 4 - Connect a test Outlook signal

Use a test mailbox. Send a customer follow-up email with realistic escalation language.

Flow:

```text
Outlook email -> Microsoft Graph -> Sentinel AI normalization -> risk recalculation -> Teams action payload
```

Verification:

```text
A test event changes a case score and appears in audit logs.
```

## Step 5 - Webhook plus delta fallback

Production event-driven mode uses Microsoft Graph change notifications. Fallback uses Microsoft Graph delta query.

Verification:

```text
Webhook validation token is echoed successfully.
Delta-sync preview returns planned steps.
Audit log records received webhook notification.
```

## Step 6 - Add production trust controls

Move secrets and telemetry to Azure services.

```text
Azure Key Vault -> secrets
Managed identity -> Azure resource access
Application Insights -> telemetry
Cosmos DB / Azure SQL -> cases, alerts, feedback, audit
Entra app roles -> RBAC
```
