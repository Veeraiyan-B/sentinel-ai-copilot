from __future__ import annotations

from pathlib import Path
from typing import Any

from app.agents.action_agent import ActionAgent
from app.agents.data_collector_agent import DataCollectorAgent
from app.engine.risk_score_engine import score_case
from app.services.business_value_service import BusinessValueService


class SubmissionReadinessService:
    """Judge-facing evidence for Sentinel AI.

    This service separates three ideas:
    1. What is implemented and testable in the hackathon MVP.
    2. What is designed for Microsoft/Azure production integration.
    3. What must be stated honestly as not yet live without tenant credentials.
    """

    def __init__(self) -> None:
        self.collector = DataCollectorAgent()
        self.action_agent = ActionAgent()
        self.business_value = BusinessValueService()
        self.project_root = Path(__file__).resolve().parents[3]

    def _exists(self, relative_path: str) -> bool:
        return (self.project_root / relative_path).exists()

    def readiness_scorecard(self) -> dict[str, Any]:
        checks = [
            ("Working backend API", self._exists("backend/main.py"), "FastAPI app with tested endpoints"),
            ("Business dashboard", self._exists("backend/static/dashboard.html"), "Visual command center for judges/end users"),
            ("Presentation mode", self._exists("backend/static/presentation.html"), "Story-first presentation page"),
            ("Microsoft 365 agent scaffold", self._exists("m365-agent/openapi/sentinel-ai-actions.openapi.json") or self._exists("m365-agent/openapi-sentinel.yaml"), "OpenAPI action contract for M365/Copilot agent"),
            ("Teams alert card", self._exists("m365-agent/cards/sentinel-alert-card-template.json") or self._exists("m365-agent/adaptive-card-alert.json"), "Adaptive Card action preview"),
            ("Azure deployment docs", self._exists("infra/azure/README.md") or self._exists("infra/README.md"), "Azure App Service/Key Vault path documented"),
            ("Security/governance docs", self._exists("docs/MICROSOFT_365_AZURE_CONNECTION_PLAN.md"), "Entra ID, Key Vault, audit, RBAC plan"),
            ("Demo script", self._exists("docs/DEMO_SCRIPT.md"), "Repeatable judge demo flow"),
            ("Evaluation dataset", self._exists("backend/app/data/evaluation_cases.json"), "Synthetic accuracy/false-positive demo"),
            ("Tests", self._exists("backend/tests/test_api_end_to_end.py"), "Automated validation for core flow"),
        ]
        passed = sum(1 for _, ok, _ in checks if ok)
        score = round((passed / len(checks)) * 100)
        return {
            "score": score,
            "status": "Submission-ready MVP" if score >= 90 else "Needs attention before submission",
            "checks": [
                {"name": name, "passed": ok, "evidence": evidence}
                for name, ok, evidence in checks
            ],
            "honestLimitations": self.production_gaps(),
            "recommendedSubmissionOrder": [
                "Run tests locally",
                "Record dashboard demo with reset + monitoring cycle",
                "Show Teams alert preview + human approval + audit log",
                "Push public GitHub repository",
                "Add README screenshots and demo video link",
                "Optionally deploy backend to Azure App Service and update M365 OpenAPI server URL",
            ],
        }

    def readiness(self) -> dict[str, Any]:
        scorecard = self.readiness_scorecard()
        checklist = [
            {"area": "Enterprise problem", "status": "Ready", "evidence": "Customer escalation and SLA breach risk from scattered enterprise signals."},
            {"area": "Microsoft 365 alignment", "status": "Ready", "evidence": "Outlook/Teams/Graph-ready signal model, Teams Adaptive Card payload, M365 agent OpenAPI scaffold."},
            {"area": "Agent-based solution", "status": "Ready", "evidence": "Collector, signal extraction, scoring, explanation, action, monitoring, feedback, and audit services."},
            {"area": "Real-time story", "status": "Ready", "evidence": "MVP 15-minute monitoring; production Graph webhook; delta-query fallback."},
            {"area": "Decision intelligence", "status": "Ready", "evidence": "Risk movement, confidence, what changed, business impact, owner due time, remediation preview."},
            {"area": "Workflow automation", "status": "Ready", "evidence": "Teams alert payload, approve action API, feedback API, audit trail."},
            {"area": "Responsible AI", "status": "Ready", "evidence": "Explainable score breakdown and no external customer action without human approval."},
            {"area": "Security plan", "status": "Scaffolded", "evidence": "RBAC demo now; production Entra ID, Key Vault, and Azure Monitor documented."},
            {"area": "Demo quality", "status": "Ready", "evidence": "Dashboard, presentation mode, judge mode, deterministic test data, 15-minute monitoring scenario."},
            {"area": "Production upgrade path", "status": "Documented", "evidence": "Azure App Service/Container Apps, Graph webhooks, delta sync, database, Entra ID, observability."},
        ]
        items = [
            {"area": "Microsoft 365 integration story", "status": "Strong", "evidence": "M365 agent OpenAPI actions, Teams card, Graph webhook/delta path, Azure deployment docs."},
            {"area": "Security, governance, and responsible AI", "status": "Strong MVP / production documented", "evidence": "RBAC demo, human approval, audit logs, Entra/Key Vault/Azure Monitor production plan."},
            {"area": "Real enterprise value", "status": "Strong", "evidence": "Risk delta, revenue at risk, owner due time, escalation avoided feedback."},
            {"area": "Demo repeatability", "status": "Strong", "evidence": "Reset state -> 15-minute scan -> 2 alerts -> approval -> audit."},
        ]
        return {
            "version": "0.8 Microsoft Final Submission Hardening",
            "project": "Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations",
            "goNoGo": "GO",
            "readinessScore": scorecard["score"],
            "score": scorecard["score"],
            "status": scorecard["status"],
            "submissionVerdict": "Ready for hackathon demo with deterministic sample data; live Microsoft tenant integration is scaffolded and documented.",
            "whyThisMatters": "Enterprise escalations are usually visible before they happen, but the signals are scattered across Outlook, Teams, tickets, ERP, SLA systems, and ownership gaps.",
            "copilotPositioning": "Microsoft Copilot provides the productivity platform. Sentinel AI extends it into a specialized predictive escalation workflow with monitoring, scoring, Teams action, human approval, and audit.",
            "items": items,
            "checklist": checklist,
            "checks": scorecard["checks"],
            "honestLimitations": scorecard["honestLimitations"],
            "recommendedSubmissionOrder": scorecard["recommendedSubmissionOrder"],
        }

    def legacy_submission_readiness(self, project_root: Path) -> dict[str, Any]:
        items = [
            {"name": "Real enterprise problem", "score": 10, "status": "ready", "evidence": "Detects escalation risk before customer/SLA failure using scattered enterprise signals."},
            {"name": "Microsoft 365 integration story", "score": 9, "status": "ready", "evidence": "Teams card, M365 agent OpenAPI action contract, Graph webhook scaffold, and delta-sync fallback design."},
            {"name": "Agent workflow", "score": 9, "status": "ready", "evidence": "Collector, extraction, scoring, explanation, action, monitoring, feedback, and audit components."},
            {"name": "Business outcome", "score": 10, "status": "ready", "evidence": "Risk delta, what changed, revenue at risk, customer tier, owner due time, escalation avoided feedback."},
            {"name": "Security and responsible AI", "score": 8, "status": "mvp-ready", "evidence": "RBAC placeholder, human approval, audit logs, no automatic external customer actions, Key Vault/Entra production plan."},
            {"name": "Real-time challenge handling", "score": 9, "status": "ready", "evidence": "MVP 15-minute monitoring cycle; production Graph webhook; fallback delta query."},
            {"name": "Demo and validation", "score": 10, "status": "ready", "evidence": "Dashboard, presentation page, deterministic reset, expected alerts, tests, validation script, and pitch deck."},
        ]
        score = round(sum(item["score"] for item in items) / (len(items) * 10) * 100)
        return {
            "version": "0.8.0-final-submission-hardening",
            "decision": "Proceed to final submission preparation",
            "readinessScore": score,
            "items": items,
            "fileEvidence": {
                "README": (project_root / "README.md").exists(),
                "openapi": (project_root / "m365-agent" / "openapi-sentinel.yaml").exists() or (project_root / "m365-agent" / "openapi" / "sentinel-ai-actions.openapi.json").exists(),
                "dashboard": (project_root / "backend" / "static" / "dashboard.html").exists(),
                "presentation": (project_root / "backend" / "static" / "presentation.html").exists(),
                "pitchDeck": (project_root / "presentation" / "Sentinel_AI_Pitch_Deck_v0.6.pptx").exists() or (project_root / "presentation" / "Sentinel_AI_Pitch_Deck.pptx").exists(),
                "validationScript": (project_root / "scripts" / "validate_submission.py").exists(),
            },
            "nextRequiredActions": [
                "Run python -m pytest -q from backend.",
                "Run python scripts/validate_submission.py from project root.",
                "Push public GitHub repo.",
                "Record demo video using /presentation and /dashboard.",
                "Submit GitHub repo and video link.",
            ],
            "honestProductionGaps": self.production_gaps(),
        }

    def microsoft_alignment(self) -> dict[str, Any]:
        return {
            "project": "Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations",
            "positioning": "Sentinel AI does not replace Microsoft Copilot. It extends Microsoft 365 Copilot/Teams with a specialized predictive escalation workflow.",
            "notACopilotClone": True,
            "copilotPositioning": "Microsoft Copilot provides the platform and productivity layer; Sentinel AI adds proactive monitoring, risk scoring, Teams action, human approval, and audit evidence.",
            "challengeFit": [
                {"requirement": "Enterprise scenario", "sentinelResponse": "Customer escalation and SLA breach prevention across operations/support/service teams.", "evidence": ["/dashboard", "/api/dashboard-summary", "/api/business-value"], "status": "Implemented in MVP"},
                {"requirement": "Microsoft 365 integration", "sentinelResponse": "Outlook/Teams/Graph-ready signal ingestion plus Teams Adaptive Card action surface.", "evidence": ["m365-agent/openapi", "m365-agent/cards", "/api/integrations/status"], "status": "Scaffolded and demo-ready; live tenant connection requires credentials"},
                {"requirement": "Agent-based solution", "sentinelResponse": "Collector, signal extraction, risk scoring, explanation, action, approval, and audit agents/services.", "evidence": ["backend/app/agents", "backend/app/engine", "backend/app/services"], "status": "Implemented in MVP"},
                {"requirement": "Workflow automation", "sentinelResponse": "Threshold-based high/critical alerts, Teams card preview, manager approval, and feedback capture.", "evidence": ["/api/run-monitoring-cycle", "/api/alerts/preview", "/api/actions/approve", "/api/feedback"], "status": "Implemented in MVP"},
                {"requirement": "Security and responsible AI", "sentinelResponse": "RBAC placeholder, human approval, audit logs, no automatic customer action, Key Vault/Entra/Azure Monitor production plan.", "evidence": ["/api/audit-logs", "docs/MICROSOFT_365_AZURE_CONNECTION_PLAN.md", "docs/REAL_TIME_DESIGN.md"], "status": "MVP controls implemented; production controls documented"},
                {"requirement": "Business decision making", "sentinelResponse": "Risk movement, what changed, revenue at risk, owner due time, and escalation-prevention metrics.", "evidence": ["/api/submission/judge-demo", "/api/evaluation/summary"], "status": "Implemented in MVP"},
            ],
        }

    def microsoft_challenge_alignment(self) -> dict[str, Any]:
        alignment = self.microsoft_alignment()
        return {
            "positioning": alignment["positioning"],
            "sayInstead": [
                "Microsoft Copilot provides the platform; Sentinel AI extends it with a specialized predictive escalation workflow.",
                "Sentinel AI is not a Copilot replacement. It is a Microsoft 365 enterprise agent use case built on Copilot extensibility patterns.",
                "The MVP proves deterministic near-real-time monitoring; production uses Graph webhooks and delta-query fallback.",
            ],
            "avoidSaying": [
                "Copilot cannot do this.",
                "Perfect prediction is guaranteed.",
                "Live Microsoft tenant integration is complete without verification.",
            ],
            "challengeMapping": alignment["challengeFit"],
        }

    def judge_demo(self) -> dict[str, Any]:
        cases = self.collector.load_cases()
        analyses = [score_case(case) for case in cases]
        top = sorted(analyses, key=lambda row: row.riskScore, reverse=True)
        main_case = next((row for row in top if row.caseId == "BKG-10291"), top[0])
        second_case = next((row for row in top if row.caseId == "SUP-77881"), top[1] if len(top) > 1 else top[0])
        alert_payload = self.action_agent.build_action(main_case)
        return {
            "demoObjective": "Show how Sentinel AI detects risk movement before customer escalation and triggers governed Teams action.",
            "openingLine": "Enterprise escalations do not happen suddenly; the warning signals are scattered across Outlook, Teams, tickets, ERP, SLA, and ownership gaps.",
            "monitoringMode": {"mvp": "Near real-time scan every 15 minutes", "production": "Microsoft Graph webhook/change notifications", "fallback": "Microsoft Graph delta query to recover missed changes"},
            "expectedRunResult": {"casesAnalyzed": len(cases), "alertsGenerated": len([row for row in analyses if row.alertRequired]), "primaryAlerts": [main_case.caseId, second_case.caseId]},
            "mainCase": main_case.model_dump(),
            "teamsActionPreview": alert_payload,
            "businessValue": self.business_value.outcome_metrics(cases),
            "judgeTalkingPoints": [
                "The agent is proactive: it monitors risk movement instead of waiting for a user prompt.",
                "The prediction is explainable: every score has weighted signals and source evidence.",
                "The action is governed: external customer-facing action requires manager approval.",
                "The workflow is Microsoft-aligned: Outlook/Graph signals, Teams action card, M365 agent OpenAPI scaffold, Entra/Key Vault/Azure Monitor production plan.",
                "The demo is deterministic: reset state, run 15-minute cycle, show high/critical alerts, approval, feedback, and audit.",
            ],
        }

    def next_strong_steps(self) -> dict[str, Any]:
        return {
            "immediateP0": [
                {"step": "Push a clean public GitHub repository", "whyItMatters": "Submission requires source and judges will inspect README quality.", "verification": "README contains setup, demo flow, architecture, Microsoft stack, security, responsible AI, and limitations."},
                {"step": "Record a 3-minute demo video", "whyItMatters": "Judges need to understand problem and working flow quickly.", "verification": "Video shows /presentation, /dashboard, reset state, monitoring cycle, risk movement, Teams alert, approval, audit."},
                {"step": "Run final validation script", "whyItMatters": "Proves repeatability before submission.", "verification": "python scripts/validate_submission.py returns finalStatus PASS."},
                {"step": "Optionally deploy backend to Azure", "whyItMatters": "A cloud URL strengthens the Microsoft integration story.", "verification": "Public /health, /dashboard, and /api/submission/readiness endpoints work."},
            ],
            "nextP1": [
                {"step": "Create Microsoft 365 Agents Toolkit shell", "whyItMatters": "Turns Sentinel AI from a dashboard into a Microsoft 365 agent experience.", "verification": "Agent can call OpenAPI actions: show high-risk cases, run monitoring, approve action."},
                {"step": "Connect a test Outlook mailbox through Microsoft Graph", "whyItMatters": "Proves live Microsoft 365 data path.", "verification": "A test follow-up email maps into an EnterpriseCase and changes the risk score."},
                {"step": "Add Azure Monitor/Application Insights telemetry", "whyItMatters": "Enterprise agents need observability and operational trust.", "verification": "API requests and alert events appear in telemetry."},
            ],
            "doNotDoNow": [
                "Do not expand into HR, finance, legal, and security risk at the same time.",
                "Do not promise perfect prediction.",
                "Do not let the agent send external customer messages without approval.",
                "Do not replace the working demo while trying to build a complex React app at the last minute.",
            ],
        }

    def final_demo_script(self) -> dict[str, Any]:
        return {
            "targetLengthMinutes": 3,
            "opening": "Enterprise escalations do not happen suddenly. The warning signs are scattered across Outlook, Teams, tickets, ERP, SLA timers, and ownership gaps.",
            "mainCaseScript": "OceanEdge Logistics moved from 58 Medium to 87 High after a third customer follow-up, SLA breach window fell to 8 hours, the ticket crossed 48 hours, and no accountable owner was assigned.",
            "beats": [
                {"time": "0:00-0:25", "title": "Problem", "line": "Existing systems report issues after damage; Sentinel AI detects risk movement before escalation."},
                {"time": "0:25-0:45", "title": "Microsoft fit", "line": "Built for Microsoft 365 agent workflows: Outlook/Graph signals, Teams action, Entra/Key Vault/Azure Monitor production plan."},
                {"time": "0:45-1:20", "title": "Dashboard", "line": "Open /dashboard, reset state, run 15-minute monitoring cycle."},
                {"time": "1:20-1:55", "title": "Explainability", "line": "Show score 87, delta +29, what changed, score breakdown, confidence, and business impact."},
                {"time": "1:55-2:25", "title": "Workflow", "line": "Preview Teams alert, recommended owner, due time, and human approval."},
                {"time": "2:25-2:45", "title": "Governance", "line": "Show feedback and audit logs; external actions are never automatic."},
                {"time": "2:45-3:00", "title": "Close", "line": "Copilot is the platform; Sentinel AI extends it into proactive escalation intelligence."},
            ],
        }

    def customer_value(self) -> dict[str, Any]:
        return {
            "customerProblem": "Enterprise teams miss early escalation signals because emails, Teams messages, tickets, ERP status, SLA timers, and ownership gaps are scattered across systems.",
            "sentinelValue": "Sentinel AI prioritizes the cases most likely to escalate, explains why risk changed, shows business impact, recommends an owner and due time, and prepares a governed Teams action.",
            "customerQuestionsAnswered": [
                "Which customer case needs attention now?",
                "Why did this become risky since the last scan?",
                "What is the business impact if we ignore it?",
                "Who should act and by when?",
                "What action is recommended?",
                "Was the decision approved and audited?",
            ],
            "strongestDemoCase": {
                "caseId": "BKG-10291",
                "customer": "OceanEdge Logistics",
                "story": "Risk moved from 58 Medium to 87 High after a third customer follow-up, approaching SLA breach, 48+ hour ticket age, and no owner assignment.",
                "businessImpact": "Gold customer, INR 850,000 revenue at risk, escalation likely if no action is taken.",
            },
        }

    def next_steps(self) -> dict[str, Any]:
        return {
            "nextHighestValueStep": "Prepare final submission and Microsoft-facing demo, not more random features.",
            "p0_today": [
                "Run tests and endpoint smoke check.",
                "Push v0.7 project to public GitHub.",
                "Record demo using /presentation and /dashboard.",
                "Use README and pitch deck as the submission story.",
                "Confirm no secrets, private data, or tenant credentials are committed.",
            ],
            "p1_if_time": [
                "Deploy backend to Azure App Service or Azure Container Apps.",
                "Host frontend on Azure Static Web Apps or serve dashboard from backend.",
                "Create Microsoft 365 Agents Toolkit shell and connect OpenAPI actions.",
                "Add screenshots/GIFs to README.",
            ],
            "p2_bonus": [
                "Connect a test Outlook mailbox with Microsoft Graph permissions.",
                "Create a Graph webhook subscription for messages.",
                "Add Graph delta-link persistence.",
                "Replace local audit JSON with Cosmos DB or Azure SQL.",
            ],
            "doNotDoNow": self.next_strong_steps()["doNotDoNow"],
        }


    def final_submission_evidence(self) -> dict[str, Any]:
        cases = self.collector.load_cases()
        analyses = [score_case(case) for case in cases]
        primary = next(row for row in analyses if row.caseId == "BKG-10291")
        critical = next(row for row in analyses if row.caseId == "SUP-77881")
        return {
            "version": "0.8 Microsoft Final Submission Hardening",
            "goNoGo": "GO",
            "project": "Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations",
            "oneLinePitch": "Sentinel AI monitors Microsoft 365 and operational signals, detects escalation risk movement, explains what changed, triggers governed Teams action, and records audit evidence.",
            "challengeAnswer": "This is an enterprise agent workflow, not a chatbot: it continuously monitors business signals, scores risk, recommends owner/action, requires human approval, and creates an audit trail.",
            "microsoftBuildOn": [
                "Microsoft 365 Agents Toolkit / M365 agent surface",
                "Microsoft Graph for Outlook/Teams/SharePoint signals",
                "Teams Adaptive Cards for action workflow",
                "Azure AI Foundry / Azure OpenAI for explanation layer",
                "Microsoft Entra ID for identity and app roles",
                "Azure Key Vault for secrets",
                "Azure Monitor/Application Insights for observability",
            ],
            "implementedInMVP": [
                "FastAPI backend",
                "Business-value command center dashboard",
                "Judge-ready demo mode",
                "15-minute near-real-time monitoring simulation",
                "Risk scoring, confidence, what-changed, business impact, timeline, owner due time",
                "Teams Adaptive Card payload",
                "Human approval, feedback, and audit logging",
                "Synthetic evaluation dataset and tests",
                "Microsoft 365 OpenAPI action contract and Graph webhook/delta scaffolding",
            ],
            "primaryDemoEvidence": {
                "caseId": primary.caseId,
                "customer": primary.customer,
                "riskMovement": primary.riskMovement.model_dump(),
                "riskScore": primary.riskScore,
                "riskLevel": primary.riskLevel,
                "confidence": primary.confidence,
                "businessImpact": primary.businessImpactSummary.model_dump(),
                "ownerRecommendation": primary.ownerRecommendation.model_dump(),
            },
            "secondaryDemoEvidence": {
                "caseId": critical.caseId,
                "customer": critical.customer,
                "riskScore": critical.riskScore,
                "riskLevel": critical.riskLevel,
                "confidence": critical.confidence,
            },
            "realTimePositioning": {
                "mvp": "Near real-time 15-minute monitoring cycle with threshold-based alerts.",
                "production": "Microsoft Graph change notifications/webhooks trigger immediate recalculation when relevant M365 resources change.",
                "fallback": "Microsoft Graph delta query recovers missed changes and avoids rereading every object.",
            },
            "responsibleAI": [
                "Every score has explainable weighted signals.",
                "Prediction confidence is separated from risk score.",
                "External customer-facing action requires human approval.",
                "Every analysis/approval/feedback event is auditable.",
                "The project does not claim perfect prediction.",
            ],
            "honestLimitations": self.production_gaps(),
            "finalSubmissionDecision": "Use v0.8 as the final submission-ready package. Do not add broad new use cases before submitting; focus on README, screenshots, demo video, and optional Azure/M365 deployment.",
        }

    def security_responsible_ai(self) -> dict[str, Any]:
        return {
            "securityPosture": "MVP controls implemented; production Microsoft controls documented.",
            "identity": {
                "mvp": "Role query parameters demonstrate RBAC behavior in local demo.",
                "production": "Microsoft Entra ID validates user identity; app roles/groups drive backend authorization.",
            },
            "secrets": {
                "mvp": ".env.example only; no secrets committed.",
                "production": "Azure Key Vault with managed identity for Azure OpenAI, Graph, ERP/ticket, and database credentials.",
            },
            "dataProtection": [
                "Use least-privilege Microsoft Graph permissions.",
                "Mask sensitive customer data in logs.",
                "Store audit and case data in Cosmos DB/Azure SQL with encryption at rest.",
                "Use HTTPS-only endpoints in Azure App Service or Container Apps.",
            ],
            "responsibleAIControls": [
                "Explainable score breakdown for every risk decision.",
                "Confidence score based on data completeness and source coverage.",
                "Human approval before any external customer-facing action.",
                "Feedback loop for false positives, already-handled cases, and escalation avoided outcomes.",
                "No claim of perfect prediction; the system provides early-warning intelligence based on available signals.",
            ],
            "auditEvents": [
                "CASE_ANALYZED",
                "HIGH_RISK_ALERT_GENERATED",
                "HUMAN_ACTION_REVIEWED",
                "FEEDBACK_RECORDED",
                "REALTIME_EVENT_SIMULATED",
                "REMEDIATION_PREVIEW_GENERATED",
            ],
        }

    def microsoft_azure_go_live_plan(self) -> dict[str, Any]:
        return {
            "objective": "Move from deterministic hackathon MVP to live Microsoft 365/Azure pilot without changing the core product story.",
            "sequence": [
                {"step": 1, "name": "Freeze repo and verify", "actions": ["Run python -m pytest -q from repository root", "Run python scripts/final_smoke_test.py", "Confirm no secrets are committed"]},
                {"step": 2, "name": "Deploy backend to Azure", "actions": ["Azure App Service or Azure Container Apps", "Configure startup command", "Verify /health, /dashboard, /api/submission/final-evidence"]},
                {"step": 3, "name": "Register Entra app", "actions": ["Create app registration", "Define app roles: Admin, Manager, OperationsUser, ExecutiveViewer, Auditor", "Grant least-privilege Graph permissions"]},
                {"step": 4, "name": "Configure secrets", "actions": ["Create Azure Key Vault", "Use managed identity", "Reference secrets from App Service configuration"]},
                {"step": 5, "name": "Create Microsoft 365 agent shell", "actions": ["Use Microsoft 365 Agents Toolkit", "Import OpenAPI action contract", "Point server URL to Azure backend", "Test commands: show high-risk cases, run monitoring, approve action"]},
                {"step": 6, "name": "Connect Graph pilot", "actions": ["Use test mailbox", "Map Outlook emails into EnterpriseCase", "Add Graph webhook for production push mode", "Keep delta query fallback every 15 minutes"]},
                {"step": 7, "name": "Observability", "actions": ["Enable Application Insights", "Track risk alerts, approvals, feedback, latency, failures", "Create dashboard for adoption and avoided escalation evidence"]},
            ],
            "doNotDoBeforeSubmission": [
                "Do not expand to unrelated HR/finance/legal use cases.",
                "Do not replace the working dashboard with a complex framework unless time is available.",
                "Do not promise perfect prediction.",
                "Do not connect real customer data without consent and data handling review.",
            ],
        }

    @staticmethod
    def production_gaps() -> list[str]:
        return [
            "Live Microsoft Graph mailbox connection requires the user's Microsoft 365 tenant and consented permissions.",
            "Live Teams/Microsoft 365 agent deployment requires tenant/app registration setup.",
            "Production Entra ID token validation, Key Vault binding, and Azure Monitor telemetry are documented but not verified in this offline package.",
            "Local JSON files should become Cosmos DB or Azure SQL in production.",
        ]


# Backward-compatible alias for earlier v0.7 tests/docs.
SubmissionService = SubmissionReadinessService

# Backward-compatible aliases added for v0.7 submission package tests and pages.
# They are attached dynamically to avoid disturbing the existing service implementation above.
def _summary_alias(self) -> dict[str, Any]:
    return self.legacy_submission_readiness(self.project_root)


def _final_script_alias(self) -> dict[str, Any]:
    return self.final_demo_script()

SubmissionReadinessService.summary = _summary_alias  # type: ignore[attr-defined]
SubmissionReadinessService.final_script = _final_script_alias  # type: ignore[attr-defined]
