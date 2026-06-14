# Validation Report - Sentinel AI v0.6

## Verified locally

```text
Backend health endpoint
Dashboard page
Presentation page
Risk scoring
Risk movement and what-changed output
Business impact summary
Owner recommendation
15-minute monitoring cycle
Threshold alerts
Teams Adaptive Card payload
Human approval API
Feedback API
Audit log API
Graph webhook validation scaffold
Graph delta-sync fallback scaffold
Evaluation summary endpoint
```

## Test result

```text
18 passed
```

## Expected monitoring result after reset

```text
casesAnalyzed: 5
alertsGenerated: 2
BKG-10291 -> High risk, +29 risk delta
SUP-77881 -> Critical risk, +12 risk delta
```

## Production dependencies not verified in this local environment

```text
Live Microsoft tenant Graph mailbox connection
Live Teams/M365 agent deployment
Actual Azure App Service deployment
Actual Entra ID role assignment
Actual Azure Key Vault binding
Actual Azure Monitor telemetry
```

These are documented as the production path and require the user's Microsoft/Azure tenant credentials.
