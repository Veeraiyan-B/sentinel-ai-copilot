# Judge Q&A Prep

## Q1: Is this replacing Microsoft 365 Copilot?

No. Sentinel AI extends Microsoft 365 Copilot and Teams. Copilot provides the platform and extensibility; Sentinel AI provides a focused predictive escalation workflow.

## Q2: Why is it predictive?

It uses early warning signals before escalation happens: repeated follow-ups, negative sentiment, delayed response, SLA breach window, aged ticket, operational delay, and owner gaps. The risk engine turns these signals into an explainable 0-100 score.

## Q3: Is it really real-time?

The MVP is near real-time with a 15-minute scheduled scan. Production design is event-driven using Microsoft Graph change notifications/webhooks, with Microsoft Graph delta query as a fallback.

## Q4: How is this safe for enterprise use?

It includes RBAC, audit logging, explainable scoring, confidence scoring, and human approval. The agent does not directly send customer-facing messages without human review.

## Q5: Why not pure LLM scoring?

For trust and auditability, deterministic rules score the risk first. The LLM layer is used for explanation, summary, and action wording, not hidden black-box scoring.

## Q6: What Microsoft technologies are used?

- Microsoft 365 Agents Toolkit / Teams surface
- Microsoft Graph-ready integration
- Teams Adaptive Card workflow
- Azure App Service / Container Apps deployment path
- Microsoft Entra ID-ready RBAC
- Azure Key Vault-ready secret management
- Azure Monitor/Application Insights production observability

## Q7: What is completed now?

- Backend API
- Dashboard UI
- Risk engine
- Confidence scoring
- Monitoring cycle
- Teams Adaptive Card payload
- Human approval API
- Audit log API
- RBAC placeholder
- Graph webhook and delta-sync scaffolds
- Tests passing

## Q8: What is not yet verified without tenant credentials?

Live Microsoft Graph mailbox access, Teams tenant deployment, Entra app role assignment, Azure Key Vault binding, and App Service deployment require tenant/Azure credentials.

## Q9: Why will an enterprise leader care?

Because this reduces surprise escalations. It gives managers early warning, evidence, and recommended action before customer dissatisfaction becomes leadership escalation or SLA failure.

## Q10: What makes this a Best Enterprise Agent candidate?

It is not a generic chatbot or document Q&A system. It is proactive, Microsoft 365 integrated, workflow-oriented, explainable, governed, and focused on real business outcomes.
