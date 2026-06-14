
# Responsible AI Plan

Sentinel AI is designed as a decision-support and workflow-assist agent, not an autonomous customer-facing decision maker.

## Guardrails

- Human approval is required before any customer-facing action.
- Every risk score includes source signals and weighted explanation.
- The agent must state confidence and data completeness.
- Missing or incomplete data should reduce confidence instead of producing fake certainty.
- Role-based access controls restrict who can analyze, approve, configure, or audit.
- Audit logs record analysis, alert, approval, feedback, and simulated Graph event actions.
- Alerts are threshold-based to reduce alert fatigue.
- Feedback captures false positives, false negatives, already handled cases, and escalation avoided outcomes.

## Limitations

Sentinel AI does not guarantee perfect prediction. It estimates escalation risk from available signals.
Full production use requires real Microsoft Graph, ticketing, ERP, Entra ID, Key Vault, Azure Monitor, and database integrations.

## Human Control

The agent may recommend an owner, due time, and customer response draft, but it does not send external messages without manager approval.
