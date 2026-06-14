# Security and Responsible AI - v0.8

## Principles

Sentinel AI is designed as a governed enterprise workflow, not an uncontrolled autonomous agent.

## Implemented in MVP

- Human approval before external customer-facing action.
- Explainable risk scores with weighted signals and evidence.
- Confidence score separate from risk score.
- Role-based access placeholder for Admin, Manager, Auditor, Viewer, OperationsUser.
- Audit log for analysis, monitoring, approval, feedback, webhook, and demo verification actions.
- No live customer data required for demo.
- No hardcoded secrets required for sample mode.

## Production controls

- Microsoft Entra ID authentication.
- Entra app roles/groups mapped to backend permissions.
- Azure Key Vault for secrets.
- Azure Monitor/Application Insights for telemetry.
- Cosmos DB or Azure SQL for audit and case persistence.
- Least-privilege Microsoft Graph permissions.
- Retention policy for case data and audit records.

## Responsible AI guardrails

- Do not claim perfect prediction.
- Show why a case is risky.
- Show what data is missing.
- Require human approval for customer-facing action.
- Allow reviewer feedback: useful, false positive, already handled, escalation avoided.
- Periodically tune scoring thresholds based on outcomes.
