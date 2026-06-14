# Validation Report - Sentinel AI v0.5

## Verified locally

- Backend imports successfully.
- Unit and API tests pass.
- Health endpoint returns 200.
- Dashboard summary endpoint returns data.
- Monitoring cycle generates high-risk alerts after demo reset.
- Dashboard is served at `/dashboard`, `/demo`, and `/`.
- Graph webhook validation-token scaffold is implemented.
- Graph delta-sync fallback preview endpoint is implemented.

## Expected test result

```text
8 passed
```

## Known intentional limitations

These are not bugs; they are MVP boundaries.

- Microsoft Graph is scaffolded, not live-connected.
- Teams/M365 agent project must be created in Microsoft 365 Agents Toolkit using your tenant.
- RBAC uses role query parameters for demo; production must use Entra token claims.
- Audit and state use local files; production should use Azure Cosmos DB or Azure SQL.
- Prediction is explainable risk scoring, not perfect future certainty.

## What is demo-ready

- End-to-end backend + dashboard demonstration.
- Sample cases and expected risk outputs.
- 15-minute monitoring cycle simulation.
- Teams card payload.
- Human approval and audit trail.
- Microsoft 365/Azure implementation path.
