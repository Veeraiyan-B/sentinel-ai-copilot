# Frontend Dashboard Implementation Guide

## What v0.3 includes

v0.3 includes a dependency-free dashboard served by the backend.

Open:

```text
http://127.0.0.1:8000/dashboard
```

The dashboard calls these backend APIs:

```text
GET  /api/dashboard-summary?role=Manager
POST /api/demo/reset-state?role=Admin
POST /api/run-monitoring-cycle?role=Manager
GET  /api/alerts/preview?role=Manager
GET  /api/audit-logs?role=Auditor
POST /api/actions/approve?role=Manager
GET  /api/integrations/status?role=Manager
```

## Why static dashboard first

For hackathon, a static dashboard is better than a heavy frontend because:

- no npm setup required
- works immediately with FastAPI
- easy to demo locally or on Azure App Service
- simple to replace later with React / Fluent UI / Teams tab

## Production frontend path

After the MVP is stable:

```text
Option 1: React + Fluent UI web dashboard
Option 2: Microsoft Teams tab
Option 3: Microsoft 365 agent conversational surface + dashboard link
```

Keep the API contract stable so the frontend can evolve without rewriting the risk engine.
