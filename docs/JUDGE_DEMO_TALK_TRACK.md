# Judge Demo Talk Track

## Opening - 20 seconds

Enterprise escalations do not happen suddenly. Before a customer escalates, weak signals already exist in Outlook, Teams, tickets, ERP status, SLA timers, and owner gaps. The problem is that these signals are scattered and managers discover them too late.

Sentinel AI connects those signals and predicts which case is becoming dangerous before it becomes a business failure.

## What Sentinel AI does - 25 seconds

Sentinel AI runs a 15-minute monitoring cycle in the MVP. It recalculates risk, compares the previous and current score, explains what changed, shows business impact, recommends an owner and due time, prepares a Teams-ready alert, requires human approval, and writes an audit log.

In production, the same flow upgrades to Microsoft Graph webhooks, with Graph delta query as a fallback.

## Live demo sequence - 2 minutes

1. Open `/dashboard`.
2. Click **Reset demo state**.
3. Click **Run 15-min monitoring cycle**.
4. Show `5 cases analyzed` and `2 alerts generated`.
5. Select `BKG-10291`.
6. Explain:
   - Previous score: 58 Medium
   - Current score: 87 High
   - Delta: +29
   - Third customer follow-up
   - SLA breach window reduced to 8 hours
   - Ticket crossed 48 hours
   - No owner assigned
   - Revenue at risk: INR 850,000
   - Recommended owner: Operations Manager
   - Action due: within 2 hours
7. Click **Preview Teams alerts**.
8. Click **Approve reviewed action**.
9. Click **Mark escalation avoided**.
10. Click **Show audit logs**.

## Microsoft alignment - 45 seconds

This is not a Copilot replacement. Microsoft Copilot provides the platform. Sentinel AI extends Microsoft 365 into a specialized predictive escalation workflow.

The production path uses Microsoft 365 Agents Toolkit, Microsoft Graph, Teams Adaptive Cards, Azure AI Foundry or Azure OpenAI, Entra ID, Key Vault, and Azure Monitor.

## Close - 20 seconds

Traditional systems report problems after they happen. Copilot improves productivity. Sentinel AI extends Microsoft 365 into proactive escalation intelligence by showing what changed, what is at risk, who must act, and how the action is governed.
