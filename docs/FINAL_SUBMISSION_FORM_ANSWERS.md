# Final Hackathon Submission Form Answers

## Project name

Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations

## Track

Enterprise Agents

## Tagline

From Microsoft 365 Signals to Enterprise Foresight

## Problem statement

Enterprise escalations do not happen suddenly. Before customers escalate or SLAs fail, warning signals already exist across Outlook emails, Teams messages, ticket age, ERP delay status, SLA timers, customer sentiment, and owner gaps. Teams often miss these signals because they are scattered across systems.

## Solution

Sentinel AI monitors these signals, calculates explainable escalation risk, shows what changed since the last scan, estimates business impact, recommends who should act by when, creates a Teams-style action card, requires human approval before external customer action, and records audit evidence.

## Microsoft alignment

Sentinel AI is designed as a Microsoft 365 enterprise agent experience:

- Microsoft 365 Agents Toolkit / M365 agent surface
- Microsoft Teams action card
- Microsoft Graph webhook/change notification production path
- Microsoft Graph delta query fallback
- Azure App Service / Azure Container Apps backend
- Microsoft Entra ID RBAC production path
- Azure Key Vault secret management
- Azure Monitor/Application Insights observability

## Why this is not just a chatbot

A chatbot waits for a user to ask a question. Sentinel AI proactively monitors risk movement and alerts managers when customer escalation risk crosses a threshold.

## Why this is not a Copilot clone

Microsoft Copilot provides the productivity platform. Sentinel AI extends Microsoft 365 into a specialized predictive escalation workflow with cross-system scoring, confidence, threshold alerting, remediation preview, approval, feedback, and audit.

## MVP real-time definition

The MVP uses a near real-time 15-minute monitoring cycle. Production upgrades to Microsoft Graph webhooks/change notifications, with Microsoft Graph delta query as fallback.

## Responsible AI

- Every risk score is explainable.
- Risk score and confidence are separated.
- Human approval is required before customer-facing action.
- Every important action is audited.
- The project does not claim perfect prediction.

## Demo steps

1. Open `/final`.
2. Open `/dashboard`.
3. Reset demo state.
4. Run 15-minute monitoring cycle.
5. Show OceanEdge Logistics moving from 58 Medium to 87 High.
6. Show what changed, revenue at risk, owner due time, and timeline.
7. Preview Teams action card.
8. Approve human action.
9. Show remediation preview and audit log.
10. Explain production path with Graph webhooks, delta query, Entra ID, Key Vault, and Azure Monitor.
