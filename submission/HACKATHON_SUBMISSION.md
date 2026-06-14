# Sentinel AI - Hackathon Submission Summary

## Project

Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations

## Track

Enterprise Agents

## Summary

Sentinel AI monitors scattered Microsoft 365 and operational signals to detect customer escalation risk before it becomes a business failure. It explains what changed, shows business impact, recommends owner and due time, triggers a Teams-style action card, requires human approval, and records audit evidence.

## What is implemented

- Working FastAPI backend
- Business dashboard
- Final submission command center
- Judge/presentation pages
- 15-minute monitoring-cycle simulation
- Risk movement and explainability
- Teams Adaptive Card payload
- Human approval
- Remediation preview
- Audit log
- Evaluation dataset
- M365 agent OpenAPI scaffold
- Graph webhook and delta fallback scaffolds

## What is production-designed

- Microsoft 365 Agents Toolkit shell
- Microsoft Graph live Outlook/Teams signal ingestion
- Azure App Service / Container Apps
- Microsoft Entra ID app roles
- Azure Key Vault
- Azure Monitor/Application Insights
- Cosmos DB / Azure SQL

## Honest limitation

The local demo uses deterministic sample data. Live tenant integration requires Microsoft/Azure credentials and tenant configuration.
