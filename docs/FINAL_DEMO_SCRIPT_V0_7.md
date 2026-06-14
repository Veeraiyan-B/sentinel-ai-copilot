# Final Demo Script v0.7

## Opening line

Enterprise escalations do not happen suddenly. The warning signals already exist in Outlook, Teams, tickets, ERP status, SLA timers, and ownership gaps. Sentinel AI connects those signals and alerts managers before the customer escalation becomes business damage.

## Demo flow

### 1. Show judge mode

Open:

```text
http://127.0.0.1:8000/judge
```

Say:

> This page shows the full Microsoft enterprise-agent story: detect, explain, act, reduce risk, and audit.

### 2. Readiness

Click `Readiness`.

Say:

> This project is not a simple chatbot. It is a specialized Microsoft 365 workflow agent built around Outlook, Teams, Graph-ready signals, Teams actions, human approval, and audit.

### 3. Monitoring cycle

Click `Reset`, then `15-min scan`.

Say:

> In the MVP, Sentinel AI runs every 15 minutes. In production, the same workflow upgrades to Microsoft Graph webhooks with delta-query fallback.

Expected result:

```text
5 cases analyzed
2 alerts generated
```

### 4. Explain BKG-10291

Say:

> OceanEdge Logistics moved from 58 Medium to 87 High. The risk increased because a third follow-up arrived, the SLA window reduced to 8 hours, the ticket crossed 48 hours, and no owner was assigned.

### 5. Show business impact

Say:

> This is a Gold customer with INR 850,000 revenue at risk. Sentinel AI recommends an Operations Manager owner and a customer update within 2 hours.

### 6. Remediation preview

Click `Remediation preview`.

Say:

> Now the agent proves business value. After human-approved recovery action, the expected risk drops below the High threshold. This is an escalation-prevention candidate.

### 7. Real-time production simulation

Click `Graph event simulation`.

Say:

> This simulates the production path. A Microsoft Graph webhook receives a new Outlook/Teams event, Sentinel AI resolves it to a case, recalculates risk, and triggers Teams action only if the threshold is crossed.

### 8. Close

Say:

> Traditional systems report issues. Copilot improves productivity. Sentinel AI extends Microsoft 365 into proactive escalation intelligence with governed action.
