# 3-Minute Demo Video Script

## 0:00-0:25 Problem

Enterprise escalations do not happen suddenly. The warning signs are scattered across Outlook, Teams, tickets, ERP status, SLA timers, and ownership gaps. Existing tools show pieces of the problem, but managers discover the risk too late.

## 0:25-0:45 Solution

Sentinel AI extends Microsoft 365 into a predictive escalation agent. It monitors signals every 15 minutes in the MVP, calculates explainable risk, shows what changed, and triggers governed Teams action.

## 0:45-1:20 Product demo

Open `/dashboard`. Reset demo state. Run the 15-minute monitoring cycle. Show that two alerts are generated.

## 1:20-1:55 Explainability

Show OceanEdge Logistics: previous risk 58, current risk 87, delta +29. Explain the new third follow-up, SLA window shrinking to 8 hours, ticket age crossing 48 hours, and no owner assigned.

## 1:55-2:25 Business action

Show revenue at risk, customer tier, recommended owner, due time, Teams alert, and human approval.

## 2:25-2:45 Governance

Show audit log and feedback. Explain that Sentinel AI recommends and humans approve.

## 2:45-3:00 Microsoft architecture

Close with the production path: M365 Agents Toolkit, Microsoft Teams, Microsoft Graph webhooks, delta query fallback, Azure App Service, Entra ID, Key Vault, and Azure Monitor.
