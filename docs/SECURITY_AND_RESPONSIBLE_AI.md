# Security and Responsible AI Plan

## Production security controls

| Area | MVP | Production |
|---|---|---|
| Authentication | Demo role parameter | Microsoft Entra ID JWT validation |
| Authorization | RBAC permission checks | Entra app roles/groups |
| Secrets | `.env.example`, no hardcoded secrets | Azure Key Vault + managed identity |
| Audit | Local JSONL audit log | Azure Monitor/Application Insights + durable audit storage |
| Data access | Synthetic sample data | Least-privilege Microsoft Graph permissions |
| External action | Human approval required | Teams/Power Automate approval workflow |
| Monitoring | Local validation/tests | Azure Monitor dashboards and alerts |

## Responsible AI principles

1. No perfect-prediction claim.
2. The system shows evidence for every risk score.
3. Confidence is separate from risk score.
4. Human approval is required before external customer action.
5. Feedback can mark false positive, already handled, wrong reason, or escalation avoided.
6. Missing/low-quality data must reduce confidence.
7. The agent is an early-warning system, not a final authority.

## Enterprise trust statement

Sentinel AI is designed for governed action. It recommends, explains, and alerts; it does not autonomously send external customer commitments without human review.
