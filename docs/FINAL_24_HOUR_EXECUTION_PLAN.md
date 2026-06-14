# Final 24-Hour Execution Plan

Use this plan to finish the hackathon submission without overbuilding.

## P0 - Must complete

### 1. Run validation

```bash
cd backend
python -m pytest -q
cd ..
python scripts/validate_submission.py
```

Success means:

- backend is healthy
- dashboard loads
- demo state resets
- monitoring cycle analyzes 5 cases
- two threshold alerts are generated
- audit log is available
- submission readiness endpoint is available

### 2. Record demo video

Recommended duration: 3 to 4 minutes.

Show:

1. Problem statement
2. Dashboard
3. Reset demo state
4. Run monitoring cycle
5. Show BKG-10291 risk movement: 58 Medium to 87 High
6. Show what changed and business impact
7. Preview Teams alert
8. Approve action
9. Show audit log
10. Explain Microsoft production path

### 3. Push public GitHub repository

Minimum repository must include:

- README.md
- backend source
- frontend/dashboard
- m365-agent folder
- infra folder
- docs folder
- presentation folder
- tests
- validation script

### 4. Submit hackathon form

Include:

- public GitHub URL
- demo video URL
- track: Enterprise Agents
- project name: Sentinel AI - Predictive Escalation Agent
- short description: Predicts escalation risk from Microsoft 365 and business signals, explains what changed, alerts managers, and keeps action governed.

## P1 - Strong if time permits

### 5. Deploy backend to Azure App Service

This improves credibility but should not break local demo.

Use `infra/azure-deploy-commands.md`.

### 6. Create Microsoft 365 Agents Toolkit shell

Use:

- `m365-agent/openapi-sentinel.yaml`
- `m365-agent/sentinel-agent-instructions.md`
- deployed backend URL

### 7. Add screenshots to README

Recommended screenshots:

- dashboard opening
- monitoring result
- case details
- Teams alert preview
- audit log

## P2 - Bonus only

- Live Graph subscription with test mailbox
- Entra ID JWT validation
- Azure Key Vault binding
- Application Insights telemetry
- Database replacement for local JSON

## Do not do now

Avoid these unless all P0 work is complete:

- rewriting in React/Next.js
- adding many new risk categories
- training a custom ML model
- adding complex ERP integration
- changing the main problem statement

The strongest submission is a focused, stable, understandable, working enterprise-agent MVP.
