# Judge Q&A Preparation

## Q1. Is this already available in Microsoft Copilot?

Microsoft Copilot provides the foundation: productivity assistance, summarization, enterprise grounding, agents, connectors, and workflow extensibility. Sentinel AI is a specialized enterprise agent built on top of that foundation. It adds cross-system case correlation, scheduled monitoring, explainable risk scoring, confidence scoring, Teams threshold alerts, human approval, and audit logging for customer escalation prevention.

## Q2. Is it really predictive?

The MVP is explainable predictive intelligence. It does not claim to know the future with certainty. It calculates the likelihood of escalation based on known early-warning signals: repeated follow-ups, delayed response, ticket age, operational delay, SLA risk, sentiment, and owner assignment.

## Q3. Why not use machine learning first?

For enterprise trust, the MVP uses deterministic scoring with clear breakdowns. This makes every decision explainable and auditable. Later, the weights can be tuned using historical escalations and feedback.

## Q4. What is real-time in the MVP?

The MVP is near real-time: a scheduled 15-minute monitoring cycle checks updated signals, recalculates risk, and triggers alerts only when thresholds are crossed.

## Q5. What is production real-time?

Production uses Microsoft Graph change notifications for event-driven updates and delta query as a fallback safety net for missed events.

## Q6. How do you avoid alert fatigue?

Low risk stays silent. Medium risk appears on the dashboard. High risk sends a Teams alert. Critical risk sends a Teams alert and manager escalation. Duplicate alerts are avoided by comparing previous and current risk scores.

## Q7. How do you keep humans in control?

The agent recommends and drafts actions, but it does not send customer-facing responses automatically. A manager must approve the action.

## Q8. What security controls are included?

MVP includes RBAC placeholder, no hardcoded secrets, audit logging, and human approval. Production uses Entra ID, Entra app roles/groups, Azure Key Vault, Azure Monitor, least-privilege Graph permissions, and managed identity.

## Q9. What business impact does this create?

It reduces missed escalations, accelerates manager response, improves customer experience, reduces SLA breaches, and gives leaders visibility into emerging operational risk.

## Q10. What is the next version?

The next version connects live Microsoft Graph data, ERP/ticketing APIs, and historical escalation feedback to improve scoring accuracy and add learning-based recommendations.
