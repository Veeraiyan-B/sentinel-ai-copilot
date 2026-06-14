# Production Gap Analysis

## What is production-style today

- explainable risk score
- risk movement and what changed
- confidence and data completeness
- business impact
- owner and due-time recommendation
- human approval before external action
- audit logging
- RBAC placeholder
- feedback loop
- Microsoft Graph webhook/delta design
- Azure deployment guide

## What is not production-complete yet

| Area | MVP status | Production requirement |
|---|---|---|
| Microsoft Graph | scaffold only | live mailbox/thread subscriptions, deltaLink storage |
| Teams/M365 Agent | OpenAPI/action files | deployed agent using M365 Agents Toolkit |
| Authentication | role query parameter | Entra ID JWT validation |
| Authorization | RBAC demo logic | Entra app roles/groups and least privilege |
| Secrets | .env pattern | Azure Key Vault with managed identity |
| Storage | JSON files | Azure SQL/Cosmos DB with retention policy |
| Audit | JSONL log | centralized audit with immutable retention |
| Observability | local tests/logs | Azure Monitor/Application Insights |
| Data quality | validation by model fields | source health monitoring and missing-data alerts |
| Prediction model | explainable rules | pilot-calibrated weights and feedback-based tuning |

## Why this is acceptable for hackathon

The challenge requires a functional working solution and a credible Microsoft ecosystem integration story. The MVP proves the core agent workflow and includes production scaffolding for Microsoft 365, Azure, security, governance, and real-time upgrade path.

## Next production milestone

The first production pilot should use one test mailbox, one ticket source, and one team channel. Do not connect every enterprise system at once.
