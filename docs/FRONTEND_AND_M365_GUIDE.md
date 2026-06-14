# Frontend and Microsoft 365 Guide

## What is implemented now

- FastAPI backend
- Static dashboard frontend
- Teams Adaptive Card payload preview
- M365 agent OpenAPI action contract
- Graph webhook validation scaffold
- Graph delta-sync fallback scaffold

## What is still tenant-dependent

These require your Microsoft/Azure tenant:

- Real Entra ID app registration
- Real Graph permissions
- Real Teams/M365 agent deployment
- Real Graph webhook subscription
- Real Azure App Service URL
- Real Key Vault and Application Insights

## Why this is acceptable for hackathon

The MVP proves the unique enterprise agent behavior without needing live private customer data:

- Deterministic sample data
- Explainable risk engine
- Monitoring cycle
- Threshold alerts
- Human approval
- Audit logging
- Microsoft 365 integration plan and scaffolding

## Recommended final build for submission

Minimum required for strong demo:

1. Backend running locally or Azure App Service.
2. Frontend dashboard working.
3. Teams/M365 agent shell calls backend actions.
4. README explains real Graph production path.
5. Demo video shows 15-minute monitoring cycle and alert.

Ideal extra:

1. Azure App Service deployment.
2. Azure Static Web Apps dashboard.
3. Basic M365 Agent Toolkit project using OpenAPI actions.
4. Screenshot of Teams-style Adaptive Card.
