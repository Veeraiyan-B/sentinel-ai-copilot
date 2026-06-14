# Final 3-Minute Demo Script - v0.8

## 0:00-0:20 - Problem

Enterprise escalations do not happen suddenly. Before a customer escalates, warning signals already exist in Outlook, Teams, tickets, ERP status, SLA timers, and ownership gaps. The problem is that these signals are scattered.

## 0:20-0:40 - Solution

Sentinel AI connects these signals and predicts which customer case is becoming dangerous. In the MVP it scans every 15 minutes; in production it upgrades to Microsoft Graph webhooks with delta-query fallback.

## 0:40-1:20 - Working Demo

Open `/dashboard`, reset state, and run the 15-minute monitoring cycle.

Expected result:

```text
5 cases analyzed
2 alerts generated
```

## 1:20-1:55 - Main Case

OceanEdge Logistics moved from 58 Medium to 87 High. The risk increased because:

- third customer follow-up arrived
- SLA breach window fell to 8 hours
- ticket crossed 48 hours
- no accountable owner was assigned

Business impact:

- Gold customer
- INR 850,000 revenue at risk
- customer escalation likely if no response happens today

## 1:55-2:25 - Teams Action and Human Approval

Show the Teams-style alert payload. The agent recommends an owner and due time, but does not send external customer communication automatically. The manager approves the reviewed response.

## 2:25-2:45 - Remediation and Audit

Show remediation preview: approved recovery actions reduce the risk. Show audit logs to prove governance.

## 2:45-3:00 - Close

Microsoft Copilot provides the platform and productivity layer. Sentinel AI extends Microsoft 365 into proactive escalation intelligence: what changed, what is at risk, who should act, by when, and what was audited.
