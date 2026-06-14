from __future__ import annotations

import os
from pathlib import Path
from typing import Any


class MicrosoftIntegrationService:
    """Readiness evidence for the Microsoft 365 + Azure path.

    This service does not call a live Microsoft tenant. It verifies that the
    project contains the assets and configuration shape required to move from
    the deterministic MVP to a tenant-connected Microsoft 365 agent.
    """

    def __init__(self) -> None:
        self.root = Path(__file__).resolve().parents[3]

    def _exists(self, relative_path: str) -> bool:
        return (self.root / relative_path).exists()

    def _env_present(self, name: str) -> bool:
        value = os.getenv(name, "").strip()
        return bool(value) and not value.startswith("<")

    def _env_status(self, names: list[str]) -> list[dict[str, Any]]:
        return [
            {
                "name": name,
                "present": self._env_present(name),
                "purpose": self._purpose_for_env(name),
            }
            for name in names
        ]

    @staticmethod
    def _purpose_for_env(name: str) -> str:
        purposes = {
            "AZURE_TENANT_ID": "Microsoft Entra tenant used for authentication and Graph access.",
            "AZURE_CLIENT_ID": "Application/client ID for the Sentinel AI app registration.",
            "AZURE_CLIENT_SECRET": "Local/dev secret for Graph access; production should prefer managed identity or Key Vault.",
            "GRAPH_MAILBOX_USER_ID": "Test mailbox or user ID used for Outlook signal ingestion.",
            "GRAPH_WEBHOOK_PUBLIC_URL": "Public HTTPS URL where Microsoft Graph can send change notifications.",
            "KEY_VAULT_URI": "Azure Key Vault URI for production secret references.",
            "APPLICATIONINSIGHTS_CONNECTION_STRING": "Azure Monitor/Application Insights telemetry connection.",
            "AZURE_OPENAI_ENDPOINT": "Azure OpenAI/Azure AI Foundry endpoint for production explanation agent.",
            "AZURE_OPENAI_API_KEY": "Local/dev key for Azure OpenAI; production should store in Key Vault.",
        }
        return purposes.get(name, "Sentinel AI production configuration value.")

    def integration_readiness(self) -> dict[str, Any]:
        required_assets = {
            "backend_api": "backend/main.py",
            "dashboard": "backend/static/dashboard.html",
            "judge_mode": "backend/static/judge.html",
            "microsoft_page": "backend/static/microsoft.html",
            "openapi_actions": "m365-agent/openapi/sentinel-ai-actions.openapi.json",
            "agent_instructions": "m365-agent/instructions/sentinel-ai-agent-instructions.md",
            "teams_card_template": "m365-agent/cards/sentinel-alert-card-template.json",
            "azure_bicep": "infra/azure/main.bicep",
            "dockerfile": "backend/Dockerfile",
            "ci_workflow": ".github/workflows/backend-ci.yml",
            "live_runbook": "docs/LIVE_MICROSOFT_INTEGRATION_RUNBOOK.md",
            "v08_runbook": "docs/V0_8_MICROSOFT_INTEGRATION_READINESS.md",
        }
        asset_results = [
            {"key": key, "path": path, "present": self._exists(path)} for key, path in required_assets.items()
        ]
        asset_score = round(sum(1 for item in asset_results if item["present"]) / len(asset_results) * 100)

        env_names = [
            "AZURE_TENANT_ID",
            "AZURE_CLIENT_ID",
            "AZURE_CLIENT_SECRET",
            "GRAPH_MAILBOX_USER_ID",
            "GRAPH_WEBHOOK_PUBLIC_URL",
            "KEY_VAULT_URI",
            "APPLICATIONINSIGHTS_CONNECTION_STRING",
            "AZURE_OPENAI_ENDPOINT",
            "AZURE_OPENAI_API_KEY",
        ]
        env_results = self._env_status(env_names)
        env_score = round(sum(1 for item in env_results if item["present"]) / len(env_results) * 100)

        # Submission readiness should not be blocked by missing live-tenant env vars.
        # Live tenant readiness is intentionally separate from hackathon MVP readiness.
        overall = round(asset_score * 0.75 + env_score * 0.25)
        live_status = "LIVE_TENANT_READY" if env_score >= 80 else "MVP_READY_LIVE_TENANT_PENDING"
        return {
            "version": "0.8.0",
            "seniorLeadDecision": "GO_FOR_SUBMISSION_WITH_MVP; CONNECT_LIVE_TENANT_IF_TIME_PERMITS",
            "whyThisVersionMatters": (
                "v0.8 turns the project from a strong local MVP into a Microsoft-integration-ready package. "
                "It makes the path to Teams/M365 Agent, Graph webhooks, Entra ID, Key Vault, Azure deployment, and telemetry explicit."
            ),
            "readinessScores": {
                "mvpAssetReadiness": asset_score,
                "liveTenantConfiguration": env_score,
                "combinedMicrosoftIntegrationReadiness": overall,
            },
            "status": live_status,
            "assetChecklist": asset_results,
            "environmentChecklist": env_results,
            "microsoftAlignment": [
                "Microsoft 365 Agents Toolkit / Microsoft 365 Copilot extensibility surface",
                "Custom-engine style backend for orchestration, risk scoring, and business workflow control",
                "Microsoft Graph webhook path for event-driven Outlook/Teams signals",
                "Graph delta-query fallback for missed events and reliable sync",
                "Teams Adaptive Card action surface with human approval",
                "Microsoft Entra ID role-based access plan",
                "Azure Key Vault and Azure Monitor production plan",
            ],
            "honestLimitations": [
                "Live Microsoft tenant connection is not verified until tenant credentials and app registration are configured.",
                "MVP uses deterministic sample enterprise data so the demo is repeatable.",
                "Production prediction quality depends on real data coverage and user feedback.",
                "Agent should not send customer-facing responses without human approval.",
            ],
            "goNoGo": {
                "hackathonSubmission": "GO",
                "liveGraphDemo": "GO_ONLY_AFTER_ENV_AND_TENANT_SETUP",
                "reason": "The working MVP and Microsoft integration assets are ready; live Graph/Entra/Azure validation requires tenant setup outside this container.",
            },
        }

    def tenant_setup_plan(self) -> dict[str, Any]:
        return {
            "goal": "Connect Sentinel AI to a real Microsoft 365/Azure tenant without weakening the stable MVP demo.",
            "principle": "Demo stability first; live tenant integration is a strong bonus, not a reason to break the submission build.",
            "phases": [
                {
                    "phase": "1. Azure App Registration",
                    "steps": [
                        "Create a Microsoft Entra app registration named Sentinel AI.",
                        "Add redirect/callback URLs only if using interactive auth; backend service mode can use confidential client credentials.",
                        "Create app roles: Admin, Manager, OperationsUser, ExecutiveViewer, Auditor.",
                        "Grant least-privilege Microsoft Graph permissions for the demo mailbox first.",
                    ],
                    "verification": "The tenant ID, client ID, and configured roles are visible in Azure portal and can be copied to app settings.",
                },
                {
                    "phase": "2. Azure Backend Deployment",
                    "steps": [
                        "Deploy backend to Azure App Service or Azure Container Apps.",
                        "Set startup command for FastAPI/uvicorn/gunicorn.",
                        "Confirm public /health, /dashboard, /judge, and /api/microsoft/integration-readiness endpoints.",
                    ],
                    "verification": "Public HTTPS endpoint returns status 200 for /health and renders /dashboard.",
                },
                {
                    "phase": "3. Key Vault + App Settings",
                    "steps": [
                        "Create Azure Key Vault.",
                        "Store Graph/Azure OpenAI/database secrets.",
                        "Use Key Vault references or managed identity from App Service.",
                        "Do not commit secrets to GitHub.",
                    ],
                    "verification": "Application settings resolve from Key Vault and /api/microsoft/integration-readiness shows configuration present.",
                },
                {
                    "phase": "4. Microsoft 365 Agent Surface",
                    "steps": [
                        "Create Microsoft 365 Agents Toolkit project in VS Code.",
                        "Import m365-agent/openapi/sentinel-ai-actions.openapi.json as action contract.",
                        "Copy instructions from m365-agent/instructions/sentinel-ai-agent-instructions.md.",
                        "Point action server URL to the Azure backend.",
                    ],
                    "verification": "Agent commands such as Show high-risk cases, Run Sentinel monitoring, and Approve action call the backend APIs.",
                },
                {
                    "phase": "5. Microsoft Graph Event Path",
                    "steps": [
                        "Expose /api/graph/webhook over public HTTPS.",
                        "Create Graph subscription for demo mailbox Inbox messages.",
                        "On notification, fetch context and run risk recalculation.",
                        "Keep 15-minute delta-sync fallback enabled.",
                    ],
                    "verification": "Sending a test email to the demo mailbox reaches /api/graph/webhook or is recovered by delta-sync fallback.",
                },
                {
                    "phase": "6. Observability and Submission Evidence",
                    "steps": [
                        "Enable Application Insights / Azure Monitor.",
                        "Capture screenshots of /judge, /dashboard, Teams agent action, and audit logs.",
                        "Run tests and scripts/validate_submission.py before recording final demo.",
                    ],
                    "verification": "Demo is repeatable and README contains screenshots, architecture, security, and limitations.",
                },
            ],
        }

    def graph_subscription_template(self, public_base_url: str | None = None) -> dict[str, Any]:
        base = (public_base_url or os.getenv("GRAPH_WEBHOOK_PUBLIC_URL") or "https://<your-public-app>.azurewebsites.net").rstrip("/")
        return {
            "purpose": "Subscribe to new/updated Outlook messages so Sentinel AI can recalculate escalation risk when customer signals change.",
            "endpointToExpose": f"{base}/api/graph/webhook",
            "sampleSubscriptionPayload": {
                "changeType": "created,updated",
                "notificationUrl": f"{base}/api/graph/webhook",
                "resource": "/users/{GRAPH_MAILBOX_USER_ID}/mailFolders('Inbox')/messages",
                "expirationDateTime": "<UTC expiration supported by Microsoft Graph for the selected resource>",
                "clientState": "<random-secret-state-value>",
            },
            "processingFlow": [
                "Graph sends validationToken during subscription creation; Sentinel AI returns it as plain text.",
                "Graph sends notification when mailbox messages change.",
                "Backend queues/fetches the changed message context from Graph.",
                "Message maps to EnterpriseCase by case ID, subject, customer, or ticket reference.",
                "Risk score recalculates and Teams alert fires only when threshold is crossed.",
                "Delta query runs every 15 minutes as fallback to recover missed changes.",
            ],
            "mvpReality": "The endpoint currently validates and accepts Graph notifications; live message fetch requires tenant credentials and Graph permissions.",
        }

    def final_go_no_go(self) -> dict[str, Any]:
        readiness = self.integration_readiness()
        return {
            "decision": "GO",
            "version": "0.8.0",
            "useForSubmission": True,
            "confidence": 92,
            "confidenceDetails": {
                "projectDirection": "High",
                "MicrosoftAlignment": "High",
                "WorkingMVP": "High",
                "LiveTenantIntegration": "Pending user tenant setup",
                "ProductionPerfectPrediction": "Not claimed",
            },
            "mustShowInDemo": [
                "Risk movement: 58 Medium -> 87 High",
                "What changed since last scan",
                "Business impact and revenue at risk",
                "Teams action preview",
                "Human approval and feedback",
                "Audit log",
                "Microsoft integration readiness page",
            ],
            "submissionOrder": [
                "Run pytest and validation script",
                "Open /judge and /dashboard",
                "Capture screenshots",
                "Push GitHub repository",
                "Record 3-minute demo video",
                "Optional: deploy backend to Azure and connect M365 Agent action contract",
            ],
            "readinessSnapshot": readiness["readinessScores"],
        }
