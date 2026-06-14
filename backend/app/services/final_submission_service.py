from __future__ import annotations

from pathlib import Path
from typing import Any

from app.agents.action_agent import ActionAgent
from app.agents.data_collector_agent import DataCollectorAgent
from app.engine.risk_score_engine import score_case
from app.services.business_value_service import BusinessValueService
from app.services.remediation_service import RemediationService
from app.services.realtime_event_service import RealtimeEventService


class FinalSubmissionService:
    """Final judge-facing evidence for the Microsoft Agents League submission.

    This service is intentionally not a machine-learning component. It packages the
    proof that Sentinel AI is Microsoft-aligned, customer-useful, responsible, and
    honest about MVP versus production capabilities.
    """

    def __init__(self) -> None:
        self.project_root = Path(__file__).resolve().parents[3]
        self.collector = DataCollectorAgent()
        self.business_value = BusinessValueService()
        self.action_agent = ActionAgent()
        self.remediation = RemediationService()
        self.realtime = RealtimeEventService()

    def _exists(self, path: str) -> bool:
        return (self.project_root / path).exists()

    def scorecard(self) -> dict[str, Any]:
        evidence = [
            {"area": "Enterprise problem", "weight": 10, "score": 10, "evidence": "Escalation/SLA risk from scattered Outlook, Teams, ticket, ERP, and ownership signals."},
            {"area": "Microsoft 365 integration", "weight": 10, "score": 9, "evidence": "M365 agent OpenAPI actions, Teams Adaptive Card payload, Graph webhook scaffold, delta fallback plan."},
            {"area": "Agent workflow", "weight": 10, "score": 9, "evidence": "Collector, signal extraction, risk scoring, explanation, action, monitoring, remediation, feedback, and audit services."},
            {"area": "Real-time challenge handling", "weight": 10, "score": 9, "evidence": "MVP 15-minute scan; production Graph change notification; delta query fallback."},
            {"area": "Business outcome", "weight": 10, "score": 10, "evidence": "Risk movement, business impact, revenue at risk, owner due time, remediation preview, escalation avoided feedback."},
            {"area": "Responsible AI", "weight": 10, "score": 9, "evidence": "Explainable score breakdown, confidence score, human approval, no automatic external customer action."},
            {"area": "Security and governance", "weight": 10, "score": 8, "evidence": "RBAC demo, audit trail, Entra ID/Key Vault/Azure Monitor production path documented."},
            {"area": "Demo and presentation", "weight": 10, "score": 10, "evidence": "Dashboard, presentation, judge mode, final mode, pitch deck, deterministic scenario, validation tests."},
            {"area": "Evaluation", "weight": 10, "score": 8, "evidence": "Synthetic evaluation dataset and test coverage; real customer-data validation remains next production step."},
            {"area": "Submission packaging", "weight": 10, "score": 10, "evidence": "README, docs, final submission answers, demo script, runbooks, and validation scripts included."},
        ]
        weighted = round(sum(item["score"] for item in evidence) / len(evidence), 1)
        return {
            "version": "0.8 Microsoft Final Submission Edition",
            "goNoGo": "GO",
            "overallReadiness": weighted,
            "decision": "Proceed to final GitHub cleanup, screenshots, optional Azure deploy, and demo video recording.",
            "evidence": evidence,
            "mustSay": [
                "Microsoft Copilot provides the productivity platform; Sentinel AI extends it with a specialized predictive escalation workflow.",
                "MVP real-time is a 15-minute near-real-time monitoring cycle; production uses Microsoft Graph webhooks with delta-query fallback.",
                "The agent does not guarantee perfect prediction; it provides explainable, confidence-scored early-warning intelligence from available signals.",
                "External customer-facing action remains human-approved and auditable.",
            ],
            "mustNotSay": [
                "Do not say Copilot cannot do this at all.",
                "Do not say prediction is perfect or guaranteed.",
                "Do not claim live tenant integration is complete unless you deploy it in your tenant.",
                "Do not expand scope into all enterprise risks during final submission preparation.",
            ],
        }

    def trust_center(self) -> dict[str, Any]:
        return {
            "trustPosition": "Enterprise-safe MVP with production security path documented.",
            "securityControls": [
                {"control": "Authentication", "mvp": "role parameter demo", "production": "Microsoft Entra ID JWT validation and app roles"},
                {"control": "Authorization", "mvp": "RBAC permissions by role", "production": "Entra app roles/groups and least-privilege access"},
                {"control": "Secrets", "mvp": ".env.example and no committed secrets", "production": "Azure Key Vault with managed identity"},
                {"control": "Audit", "mvp": "audit_log.jsonl", "production": "Azure Monitor/Application Insights and durable audit store"},
                {"control": "Human approval", "mvp": "approve/reject API and audit event", "production": "Teams approval workflow/Power Automate with policy controls"},
                {"control": "Data minimization", "mvp": "synthetic sample data", "production": "least-privilege Graph permissions and masking in logs"},
                {"control": "Explainability", "mvp": "score breakdown + confidence", "production": "model/rule versioning and evidence trace"},
            ],
            "responsibleAI": {
                "humanInTheLoop": True,
                "externalActionRequiresApproval": True,
                "scoreIsExplainable": True,
                "confidenceIsSeparatedFromRisk": True,
                "unknownsAreDisclosed": True,
            },
            "honestProductionGaps": [
                "Live Microsoft Graph mailbox permissions must be configured in the user's tenant.",
                "Teams/Microsoft 365 agent deployment requires tenant/app registration setup.",
                "Azure Key Vault and Entra token validation are documented but not live inside the local demo.",
                "Real accuracy requires validation on the customer's historical escalation data.",
            ],
        }

    def live_integration_plan(self) -> dict[str, Any]:
        return {
            "objective": "Move from local MVP to Microsoft 365 live proof without disturbing the working demo.",
            "phases": [
                {
                    "phase": "P0 Local proof",
                    "status": "Implemented",
                    "steps": ["Run tests", "Open /final and /dashboard", "Reset demo state", "Run 15-minute monitoring cycle", "Show Teams card, approval, remediation, audit"],
                    "verification": "32+ tests pass and two expected alerts are generated after reset.",
                },
                {
                    "phase": "P1 Azure backend",
                    "status": "Ready to execute",
                    "steps": ["Create Azure resource group", "Deploy FastAPI to Azure App Service or Container Apps", "Set app settings", "Verify /health and /final"],
                    "verification": "Public HTTPS backend URL works for /health, /api/submission/readiness, and /api/final/scorecard.",
                },
                {
                    "phase": "P2 Microsoft 365 agent shell",
                    "status": "Scaffolded",
                    "steps": ["Create Microsoft 365 Agents Toolkit project", "Import OpenAPI actions", "Point server URL to Azure backend", "Test commands: show high-risk cases, run monitoring, approve action"],
                    "verification": "Agent can call Sentinel AI APIs from Teams/M365 surface.",
                },
                {
                    "phase": "P3 Microsoft Graph live signal",
                    "status": "Scaffolded",
                    "steps": ["Register Entra app", "Grant least-privilege mail permissions", "Create Graph subscription", "Validate webhook", "Send test customer follow-up email", "Map event to EnterpriseCase"],
                    "verification": "A test email changes risk and triggers a high-risk Teams alert.",
                },
                {
                    "phase": "P4 Production hardening",
                    "status": "Documented",
                    "steps": ["Enable Key Vault", "Enable Azure Monitor", "Replace JSON files with Cosmos DB/Azure SQL", "Enable Entra app roles", "Run historical data evaluation"],
                    "verification": "Security review passes and system telemetry/audit events are visible.",
                },
            ],
            "liveProofPriority": "For the hackathon, prioritize P1 Azure backend and P2 agent shell only if time allows; do not break the local deterministic demo.",
        }

    def demo_evidence(self) -> dict[str, Any]:
        cases = self.collector.load_cases()
        analyses = [score_case(case) for case in cases]
        primary = next(row for row in analyses if row.caseId == "BKG-10291")
        case = next(case for case in cases if case.caseId == "BKG-10291")
        remediation = self.remediation.remediation_preview(case, profile="manager_recovery")
        return {
            "demoPath": ["/final", "/dashboard", "/judge", "/presentation", "/docs"],
            "expectedMonitoringResult": {"casesAnalyzed": len(cases), "alertsGenerated": sum(1 for row in analyses if row.alertRequired)},
            "primaryCase": {
                "caseId": primary.caseId,
                "customer": primary.customer,
                "previousRiskScore": primary.riskMovement.previousScore,
                "currentRiskScore": primary.riskScore,
                "riskDelta": primary.riskMovement.delta,
                "riskLevel": primary.riskLevel,
                "confidence": primary.confidence,
                "businessImpact": primary.businessImpactSummary.model_dump(),
                "recommendedAction": primary.recommendation,
                "whatChanged": primary.riskMovement.whatChanged,
                "timeline": [event.model_dump() for event in primary.timeline],
            },
            "teamsAlertAvailable": True,
            "remediationPreview": {
                "beforeRisk": remediation["before"]["riskScore"],
                "afterRisk": remediation["after"]["riskScore"],
                "riskReducedBy": remediation["riskReducedBy"],
                "businessOutcome": remediation["businessOutcome"],
            },
            "videoFlow": [
                "Open /final and state the problem.",
                "Open /dashboard, reset demo state, run 15-minute cycle.",
                "Show OceanEdge moved from 58 Medium to 87 High.",
                "Show what changed, business impact, owner due time, and Teams alert.",
                "Show human approval, feedback, remediation preview, and audit.",
                "Close with Microsoft architecture: M365 Agents Toolkit, Teams, Graph, Azure, Entra, Key Vault, Monitor.",
            ],
        }

    def submission_pack(self) -> dict[str, Any]:
        required = [
            "README.md",
            "backend/main.py",
            "backend/static/dashboard.html",
            "backend/static/judge.html",
            "backend/static/final.html",
            "m365-agent/openapi/sentinel-ai-actions.openapi.json",
            "m365-agent/cards/sentinel-alert-card-template.json",
            "m365-agent/appPackage/manifest.json",
            "docs/FINAL_SUBMISSION_FORM_ANSWERS.md",
            "docs/SECURITY_AND_RESPONSIBLE_AI.md",
            "docs/DEMO_VIDEO_SCRIPT_3_MIN.md",
            "scripts/validate_submission.py",
        ]
        missing = [path for path in required if not self._exists(path)]
        return {
            "ready": len(missing) == 0,
            "requiredFiles": required,
            "missing": missing,
            "githubChecklist": [
                "Keep repo public.",
                "Put 8-10 screenshots in README or docs/screenshots.",
                "Add a demo video link near the top of README.",
                "Mention MVP limits honestly.",
                "Do not commit secrets or tenant-specific credentials.",
            ],
            "submissionFields": {
                "projectName": "Sentinel AI - Predictive Escalation Agent for Microsoft 365 Enterprise Operations",
                "track": "Enterprise Agents",
                "tagline": "From Microsoft 365 Signals to Enterprise Foresight",
                "oneLine": "Sentinel AI monitors scattered Microsoft 365 and operational signals, predicts escalation risk, explains what changed, and triggers governed Teams action before customer damage.",
            },
        }
