# Security and Responsible AI - v0.8

## Security Model

### MVP

- Role-based access is demonstrated with role parameters.
- No secrets are committed.
- `.env.example` documents required configuration.
- Every analysis/action/feedback event can be audited.

### Production

- Microsoft Entra ID validates identity.
- Entra app roles/groups control backend permissions.
- Azure Key Vault stores secrets.
- Managed identity is preferred for service-to-service access.
- Azure Monitor/Application Insights tracks operational events.
- Local JSON files move to Cosmos DB or Azure SQL.
- Microsoft Graph permissions use least privilege.

## Responsible AI Controls

- The agent does not claim perfect prediction.
- Every score includes weighted evidence and source signals.
- Risk score and prediction confidence are separate.
- Human approval is required before customer-facing action.
- Feedback captures useful, false positive, already handled, and escalation avoided outcomes.
- Audit logs preserve decision history.

## Audit Events

- CASE_ANALYZED
- HIGH_RISK_ALERT_GENERATED
- HUMAN_ACTION_REVIEWED
- FEEDBACK_RECORDED
- REALTIME_EVENT_SIMULATED
- REMEDIATION_PREVIEW_GENERATED

## Data Handling

Demo data is synthetic. Real customer data must be connected only after tenant consent, permission review, and privacy approval.
