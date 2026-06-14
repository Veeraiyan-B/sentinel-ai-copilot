# Sentinel AI Presentation Runbook

## Final positioning

**Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations**

**Tagline:** From Microsoft 365 Signals to Enterprise Foresight

**One-line story:** Sentinel AI monitors Microsoft 365 and operational signals every 15 minutes, calculates explainable escalation risk, alerts managers in Teams, and keeps humans in control before customer-facing action.

---

## What to say in the first 20 seconds

> Enterprise escalations do not happen suddenly. Before a customer escalates, there are signals in Outlook, Teams, tickets, ERP status, SLA clocks, and owner gaps. Existing systems show these signals separately. Sentinel AI connects them, calculates escalation risk, explains why, and alerts the right manager before damage happens.

---

## Demo flow

1. Open the dashboard.
   - URL: `http://127.0.0.1:8000/dashboard`
   - Say: "This is the operations risk dashboard. Low and Medium risks stay visible. High and Critical risks trigger action."

2. Click **Reset Demo State**.
   - Say: "I reset the previous scores to show a clean threshold-crossing event."

3. Click **Run 15-Min Monitoring Cycle**.
   - Say: "This simulates the MVP near real-time scan. In production, the same flow is triggered by Microsoft Graph change notifications, with delta-query fallback."
   - Expected result: `casesAnalyzed: 5`, `alertsGenerated: 2`.

4. Open `BKG-10291`.
   - Say: "OceanEdge Logistics moved from Medium risk to High risk. The score is 87 with 89% confidence."
   - Mention signals: repeated follow-up, negative sentiment, delay, no response, aged ticket, SLA window, no owner.

5. Preview Teams alerts.
   - Say: "The action agent prepares a Teams Adaptive Card. The card contains the risk score, reasons, recommendation, and actions."

6. Approve human action.
   - Say: "Sentinel AI recommends; a manager approves. This is responsible AI and enterprise-safe."

7. Show audit logs.
   - Say: "Every analysis, alert, and approval is recorded for governance."

---

## Why this is not basic Copilot

Do not say: "Copilot cannot do this."

Say:

> Microsoft 365 Copilot is the productivity and extensibility platform. Sentinel AI is a specialized enterprise agent built on top of that platform. It adds scheduled monitoring, cross-system risk scoring, confidence scoring, threshold alerts, human approval, and audit logging for customer escalation prevention.

---

## Real-time wording

Use this wording exactly:

> MVP uses near real-time scheduled monitoring every 15 minutes. Production upgrades to event-driven Microsoft Graph webhooks, and Graph delta query acts as a fallback safety net to recover missed changes.

Do not say:

> It predicts everything perfectly in real time.

---

## Confidence wording

Use this wording exactly:

> Sentinel AI does not claim magic prediction. It provides an explainable risk score and confidence level based on available signals and data completeness.

---

## Closing line

> Traditional systems report problems. Copilot improves productivity. Sentinel AI predicts escalation risk and triggers governed action before the customer escalates.
