# Final Judge Q&A - Sentinel AI v0.8

## Is this just another Copilot clone?

No. Copilot is the Microsoft productivity and extensibility platform. Sentinel AI is a specialized enterprise agent workflow built on top of that ecosystem. It monitors escalation signals, scores risk, explains what changed, triggers Teams-style action, requires human approval, and audits outcomes.

## Is the prediction guaranteed?

No. The system does not claim perfect prediction. It provides explainable risk scoring based on available enterprise signals. The MVP guarantees deterministic analysis, threshold alerting, human approval, and audit evidence.

## Why does this solve a real enterprise problem?

Escalations rarely happen suddenly. They are preceded by repeated customer follow-ups, slow responses, aged tickets, operational delays, SLA pressure, negative sentiment, and missing ownership. Those signals are usually scattered across systems. Sentinel AI connects them and prioritizes where managers should act now.

## Why is this Microsoft aligned?

The solution is designed around Microsoft 365 agent surfaces, Outlook/Teams/Graph signals, Teams Adaptive Cards, Entra ID-ready RBAC, Azure deployment, Key Vault-ready secrets, and Azure Monitor-ready observability.

## What is working in the MVP?

- Dashboard and judge mode
- Risk scoring and confidence
- 15-minute monitoring cycle
- Risk movement and what-changed analysis
- Business impact and owner due time
- Teams card payload
- Human approval
- Feedback loop
- Audit log
- Remediation preview
- Graph event simulation and webhook scaffold
- OpenAPI action contract

## What still requires live setup?

- Microsoft Graph live mailbox consent
- Microsoft 365/Teams agent deployment
- Entra ID JWT validation and app roles
- Azure Key Vault binding
- Application Insights telemetry
- Production database and ERP/ticket API integrations

## What should the final demo prove?

The demo should prove the value loop:

```text
Risk appears -> Sentinel detects movement -> explains why -> shows impact -> recommends owner/due time -> Teams action -> human approval -> risk reduction preview -> audit evidence
```
