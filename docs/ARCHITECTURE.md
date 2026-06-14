# Architecture

## Agent responsibilities

### Data Collector Agent

MVP: reads sample JSON.

Production:

- Outlook/Teams/SharePoint via Microsoft Graph
- ERP API
- ticketing API
- SLA system

### Signal Extraction Agent

Converts raw case data into enterprise risk signals.

### Risk Scoring Engine

Calculates deterministic score and score breakdown.

### Explanation Agent

Creates business-readable explanation.

MVP uses deterministic text. Production can use Azure OpenAI / Azure AI Foundry with strict grounding on score breakdown.

### Action Agent

Creates Teams-style Adaptive Card payload and requires human approval.

## Why rule-based first

For hackathon and early production, rule-based scoring is safer than black-box ML because it is:

- explainable
- testable
- deterministic
- easy to demo
- easy to audit

ML or feedback-driven tuning can be added after enough real historical data is collected.
