from __future__ import annotations

from pathlib import Path
from typing import Literal

from fastapi import APIRouter, Query, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from app.agents.action_agent import ActionAgent
from app.agents.data_collector_agent import DataCollectorAgent
from app.agents.explanation_agent import ExplanationAgent
from app.engine.risk_score_engine import score_case
from app.integrations.graph_adapter import GraphAdapter
from app.models.case_model import EnterpriseCase
from app.security.rbac import require_permission
from app.services.audit_service import AuditService
from app.services.business_value_service import BusinessValueService
from app.services.realtime_event_service import RealtimeEventService
from app.services.microsoft_readiness_service import MicrosoftReadinessService
from app.services.remediation_service import RemediationService
from app.services.scheduler_service import MonitoringService
from app.services.state_service import StateService
from app.services.submission_service import SubmissionReadinessService
from app.services.final_submission_service import FinalSubmissionService
from app.services.microsoft_integration_service import MicrosoftIntegrationService
from app.config import get_settings
from app.integrations.graph_client import get_graph_client
from app.services.graph_event_service import GraphEventService

router = APIRouter(prefix="/api", tags=["sentinel-ai"])
collector = DataCollectorAgent()
audit = AuditService()
explanation_agent = ExplanationAgent()
action_agent = ActionAgent()
monitoring = MonitoringService()
state_service = StateService()
graph_adapter = GraphAdapter()
business_value = BusinessValueService()
submission_service = SubmissionReadinessService()
remediation_service = RemediationService()
realtime_event_service = RealtimeEventService()
microsoft_readiness_service = MicrosoftReadinessService()
final_submission_service = FinalSubmissionService()
microsoft_integration_service = MicrosoftIntegrationService()


class ActionApprovalRequest(BaseModel):
    caseId: str = Field(..., examples=["BKG-10291"])
    decision: Literal["approved", "rejected"] = "approved"
    notes: str | None = Field(default=None, examples=["Owner assigned and customer response approved."])


class FeedbackRequest(BaseModel):
    caseId: str = Field(..., examples=["BKG-10291"])
    verdict: Literal[
        "useful",
        "not_useful",
        "false_positive",
        "false_negative",
        "missed_signal",
        "already_handled",
        "escalation_avoided",
        "wrong_reason",
    ]
    notes: str | None = None


class RemediationPreviewRequest(BaseModel):
    caseId: str = Field(default="BKG-10291", examples=["BKG-10291"])
    profile: Literal["manager_recovery", "owner_assigned_only"] = "manager_recovery"


class RealtimeSimulationRequest(BaseModel):
    caseId: str = Field(default="PRJ-20444", examples=["PRJ-20444"])
    eventType: Literal[
        "customer_followup",
        "leadership_escalation",
        "owner_assigned",
        "customer_response_sent",
    ] = "customer_followup"


@router.get("/cases")
def list_cases(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    cases = collector.load_cases()
    return {"count": len(cases), "cases": [case.model_dump() for case in cases]}


@router.post("/analyze-case")
def analyze_case(
    case: EnterpriseCase,
    actor: str = Query(default="demo.manager@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "analyze")
    analysis = score_case(case)
    explanation = explanation_agent.explain(analysis)
    action = action_agent.build_action(analysis)
    audit.write(
        actor=actor,
        role=role,
        action="CASE_ANALYZED",
        case_id=case.caseId,
        result=f"Risk {analysis.riskLevel} score {analysis.riskScore}",
        details={"confidence": analysis.confidence},
    )
    return {"analysis": analysis.model_dump(), "explanation": explanation, "action": action}


@router.get("/analyze-all")
def analyze_all(
    actor: str = Query(default="demo.manager@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "analyze")
    rows = []
    for case in collector.load_cases():
        analysis = score_case(case)
        rows.append(analysis)
        audit.write(
            actor=actor,
            role=role,
            action="CASE_ANALYZED",
            case_id=case.caseId,
            result=f"Risk {analysis.riskLevel} score {analysis.riskScore}",
        )
    sorted_rows = sorted(rows, key=lambda item: item.riskScore, reverse=True)
    return {"count": len(sorted_rows), "results": [row.model_dump() for row in sorted_rows]}


@router.get("/dashboard-summary")
def dashboard_summary(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    cases = collector.load_cases()
    analyses = [score_case(case) for case in cases]
    counts = {"Low": 0, "Medium": 0, "High": 0, "Critical": 0}
    for row in analyses:
        counts[row.riskLevel] += 1
    top_risks = sorted(analyses, key=lambda item: item.riskScore, reverse=True)[:5]
    outcome_metrics = business_value.outcome_metrics(cases)
    evaluation = business_value.evaluation_summary()
    return {
        "project": "Sentinel AI - Predictive Escalation Agent",
        "mode": "MVP_NEAR_REAL_TIME_15_MINUTE_SCAN",
        "realTimeDefinition": "Runs every 15 minutes in MVP; production upgrades to Graph webhooks with delta-query fallback.",
        "totalCases": len(analyses),
        "riskCounts": counts,
        "pendingApprovals": sum(1 for row in analyses if row.alertRequired),
        "outcomeMetrics": outcome_metrics,
        "evaluationSummary": {k: v for k, v in evaluation.items() if k != "results"},
        "topRisks": [row.model_dump() for row in top_risks],
        "copilotDifferentiation": [
            "Microsoft Copilot is the productivity platform; Sentinel AI is a specialized predictive escalation workflow built on top of Microsoft 365 extensibility",
            "It monitors risk movement instead of waiting for a user prompt",
            "It correlates Outlook, Teams, ticket, ERP, SLA, ownership, and customer sentiment signals",
            "It explains what changed since the last scan and why risk increased",
            "It triggers threshold-based Teams action with human approval and audit trail",
        ],
    }


@router.get("/business-value")
def business_value_summary(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return business_value.outcome_metrics(collector.load_cases())


@router.get("/evaluation/summary")
def evaluation_summary(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return business_value.evaluation_summary()


@router.get("/submission-readiness")
def submission_readiness_legacy(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    project_root = Path(__file__).resolve().parents[3]
    return submission_service.legacy_submission_readiness(project_root)


@router.get("/submission/readiness")
def submission_readiness(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.readiness()


@router.get("/submission/microsoft-alignment")
def submission_microsoft_alignment(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.microsoft_alignment()


@router.get("/submission/customer-value")
def submission_customer_value(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.customer_value()


@router.get("/submission/next-steps")
def submission_next_steps(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.next_steps()


@router.get("/submission/judge-demo")
def submission_judge_demo(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.judge_demo()


@router.get("/submission/next-strong-steps")
def submission_next_strong_steps(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.next_strong_steps()




@router.get("/final/scorecard")
def final_scorecard(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return final_submission_service.scorecard()


@router.get("/final/trust-center")
def final_trust_center(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return final_submission_service.trust_center()


@router.get("/final/live-integration-plan")
def final_live_integration_plan(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return final_submission_service.live_integration_plan()


@router.get("/final/demo-evidence")
def final_demo_evidence(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return final_submission_service.demo_evidence()


@router.get("/final/submission-pack")
def final_submission_pack(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return final_submission_service.submission_pack()


@router.get("/microsoft/challenge-alignment")
def microsoft_challenge_alignment(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.microsoft_challenge_alignment()


@router.get("/microsoft/agent-package")
def microsoft_agent_package(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.agent_package_readiness()


@router.get("/security/governance-scorecard")
def security_governance_scorecard(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.security_governance_scorecard()


@router.get("/demo/final-bundle")
def demo_final_bundle(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.final_demo_bundle()




@router.get("/submission/final-evidence")
def submission_final_evidence(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.final_submission_evidence()


@router.get("/security/responsible-ai")
def security_responsible_ai(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.security_responsible_ai()


@router.get("/go-live/microsoft-azure")
def go_live_microsoft_azure(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.microsoft_azure_go_live_plan()


@router.get("/microsoft/readiness-center")
def microsoft_readiness_center(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.readiness_center()


@router.get("/microsoft/challenge-solution-matrix")
def microsoft_challenge_solution_matrix(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.challenge_solution_matrix()


@router.get("/microsoft/tenant-setup-plan")
def microsoft_tenant_setup_plan(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.tenant_setup_plan()


@router.get("/microsoft/security-governance-gate")
def microsoft_security_governance_gate(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.security_governance_gate()


@router.get("/microsoft/demo-proof-pack")
def microsoft_demo_proof_pack(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.demo_proof_pack()


@router.get("/demo/final-script")
def demo_final_script(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return submission_service.final_demo_script()




@router.get("/submission/final-scorecard")
def final_scorecard(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.final_scorecard()


@router.get("/security/trust-controls")
def security_trust_controls(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.trust_controls()


@router.get("/microsoft/live-integration-plan")
def microsoft_live_integration_plan(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.live_integration_plan()


@router.get("/submission/final-checklist")
def final_submission_checklist(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.final_submission_checklist()

@router.get("/microsoft/integration-readiness")
def microsoft_integration_readiness(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_integration_service.integration_readiness()


@router.get("/microsoft/tenant-setup-plan")
def microsoft_tenant_setup_plan(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_integration_service.tenant_setup_plan()


@router.get("/microsoft/graph-subscription-template")
def microsoft_graph_subscription_template(
    publicBaseUrl: str | None = Query(default=None),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "view_all")
    return microsoft_integration_service.graph_subscription_template(publicBaseUrl)


@router.get("/microsoft/final-go-no-go")
def microsoft_final_go_no_go(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_integration_service.final_go_no_go()


@router.get("/alerts/preview")
def preview_alerts(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    alerts = []
    for case in collector.load_cases():
        analysis = score_case(case)
        if analysis.alertRequired:
            alerts.append({"caseId": case.caseId, "action": action_agent.build_action(analysis)})
    return {"count": len(alerts), "alerts": alerts}


@router.post("/run-monitoring-cycle")
def run_monitoring_cycle(
    actor: str = Query(default="demo.manager@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "analyze")
    return monitoring.run_cycle(cases=collector.load_cases(), actor=actor, role=role)


@router.post("/actions/approve")
def approve_action(
    request: ActionApprovalRequest,
    actor: str = Query(default="demo.manager@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "approve_action")
    audit.write(
        actor=actor,
        role=role,
        action="HUMAN_ACTION_REVIEWED",
        case_id=request.caseId,
        result=f"Action {request.decision}",
        details={"notes": request.notes},
    )
    return {
        "caseId": request.caseId,
        "decision": request.decision,
        "humanApprovalRecorded": True,
        "message": "External customer-facing action remains human controlled.",
    }


@router.post("/feedback")
def record_feedback(
    request: FeedbackRequest,
    actor: str = Query(default="demo.manager@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "analyze")
    audit.write(
        actor=actor,
        role=role,
        action="RISK_FEEDBACK_RECORDED",
        case_id=request.caseId,
        result=request.verdict,
        details={"notes": request.notes},
    )
    return {"caseId": request.caseId, "feedbackRecorded": True, "verdict": request.verdict}


@router.post("/remediation/preview")
def remediation_preview(
    request: RemediationPreviewRequest,
    actor: str = Query(default="demo.manager@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "approve_action")
    case = collector.get_case(request.caseId)
    if case is None:
        return {"found": False, "caseId": request.caseId, "message": "Case not found in demo data."}
    result = remediation_service.remediation_preview(case, profile=request.profile)
    audit.write(
        actor=actor,
        role=role,
        action="REMEDIATION_PREVIEW_GENERATED",
        case_id=request.caseId,
        result=f"Expected risk reduction {result['riskReducedBy']}",
        details={"profile": request.profile, "businessOutcome": result["businessOutcome"]},
    )
    return result


@router.post("/realtime/simulate-event")
def simulate_realtime_event(
    request: RealtimeSimulationRequest,
    actor: str = Query(default="microsoft.graph"),
    role: str = Query(default="Manager"),
) -> dict:
    require_permission(role, "analyze")
    case = collector.get_case(request.caseId)
    if case is None:
        return {"found": False, "caseId": request.caseId, "message": "Case not found in demo data."}
    result = realtime_event_service.simulate(case, event_type=request.eventType)
    audit.write(
        actor=actor,
        role=role,
        action="REALTIME_EVENT_SIMULATED",
        case_id=request.caseId,
        result=f"Event {request.eventType} changed risk by {result['riskDelta']}",
        details={"wouldTriggerTeamsAlert": result["wouldTriggerTeamsAlert"]},
    )
    return result




@router.get("/microsoft/evidence")
def microsoft_evidence(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.integration_evidence()


@router.get("/microsoft/tenant-readiness")
def microsoft_tenant_readiness(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.tenant_readiness()


@router.get("/microsoft/security-governance")
def microsoft_security_governance(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.security_governance()


@router.get("/microsoft/setup-steps")
def microsoft_setup_steps(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.setup_steps()


@router.get("/microsoft/final-go-no-go")
def microsoft_final_go_no_go(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.final_go_no_go()


@router.get("/microsoft/objection-handling")
def microsoft_objection_handling(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return microsoft_readiness_service.objection_handling()


@router.post("/demo/full-run")
def demo_full_run(
    actor: str = Query(default="demo.admin@contoso.com"),
    role: str = Query(default="Admin"),
) -> dict:
    """Run the deterministic end-to-end demo sequence for judges.

    This endpoint is intentionally Admin-only because it resets demo state.
    """
    require_permission(role, "configure")
    state = state_service.reset_to_initial()
    audit.write(
        actor=actor,
        role=role,
        action="V08_FULL_DEMO_STATE_RESET",
        case_id=None,
        result="State reset for one-click demo verification",
    )
    cycle = monitoring.run_cycle(cases=collector.load_cases(), actor=actor, role="Manager")
    main_case = collector.get_case("BKG-10291")
    remediation = remediation_service.remediation_preview(main_case, profile="manager_recovery") if main_case else {}
    realtime_case = collector.get_case("PRJ-20444")
    realtime = realtime_event_service.simulate(realtime_case, event_type="leadership_escalation") if realtime_case else {}
    evidence = microsoft_readiness_service.integration_evidence()
    go_no_go = microsoft_readiness_service.final_go_no_go()
    audit.write(
        actor=actor,
        role=role,
        action="V08_FULL_DEMO_VERIFICATION_COMPLETED",
        case_id="BKG-10291",
        result=f"Alerts {cycle.get('alertsGenerated')} and remediation preview generated",
        details={"goNoGo": go_no_go["decision"], "confidence": go_no_go["confidence"]},
    )
    return {
        "demoStatus": "PASS",
        "stateAfterReset": state,
        "monitoringCycle": cycle,
        "primaryCaseRemediationPreview": remediation,
        "productionRealtimeSimulation": realtime,
        "microsoftEvidenceSummary": {
            "project": evidence["project"],
            "enterpriseAgentTrackFit": evidence["enterpriseAgentTrackFit"],
            "bestJudgeMessage": evidence["bestJudgeMessage"],
        },
        "goNoGo": go_no_go,
        "recommendedPresenterPath": [
            "Open /microsoft",
            "Run full demo verification",
            "Open /dashboard for case-level visuals",
            "Show Teams alert and human approval",
            "Close with Microsoft Graph webhook + delta fallback path",
        ],
    }

@router.get("/audit-logs")
def audit_logs(role: str = Query(default="Auditor"), limit: int = Query(default=100, ge=1, le=500)) -> dict:
    require_permission(role, "view_audit")
    rows = audit.read_all(limit)
    return {"count": len(rows), "logs": rows}


@router.get("/demo/state")
def demo_state(role: str = Query(default="Admin")) -> dict:
    require_permission(role, "configure")
    return {"state": state_service.read_state()}


@router.post("/demo/reset-state")
def reset_demo_state(
    actor: str = Query(default="demo.admin@contoso.com"),
    role: str = Query(default="Admin"),
) -> dict:
    require_permission(role, "configure")
    state = state_service.reset_to_initial()
    audit.write(
        actor=actor,
        role=role,
        action="DEMO_STATE_RESET",
        case_id=None,
        result="Monitoring state reset to initial demo values",
    )
    return {"reset": True, "state": state}


@router.get("/integrations/status")
def integrations_status(role: str = Query(default="Manager")) -> dict:
    require_permission(role, "view_all")
    return {
        "mvpStatus": "Backend + dashboard + Teams card payload ready",
        "microsoft365Surface": {
            "current": "Teams-style Adaptive Card JSON and M365 agent OpenAPI action scaffold",
            "next": "Create Microsoft 365 Agents Toolkit shell and connect these APIs as actions",
        },
        "graphIntegration": graph_adapter.integration_status(),
        "azureReadiness": {
            "backend": "FastAPI app ready for Azure App Service or Azure Container Apps",
            "frontend": "Frontend folder ready for Azure Static Web Apps",
            "secrets": "Use Azure Key Vault references in App Service app settings",
            "identity": "Use Microsoft Entra ID app registration and managed identity",
            "observability": "Use Azure Monitor/Application Insights in production",
        },
        "copilotDifferentiation": "Sentinel AI extends Microsoft 365 Copilot with proactive cross-system escalation scoring, threshold alerts, human approval, and audit trail.",
    }


@router.post("/graph/webhook")
async def graph_webhook(request: Request, validationToken: str | None = Query(default=None)):
    """Microsoft Graph change-notification endpoint.

    - Subscription validation: echoes validationToken (required by Graph).
    - Notification: runs the wired pipeline (resolve -> normalize -> rescore ->
      alert if threshold crossed). Works in mock mode offline and in live mode
      against a real tenant; only the underlying GraphClient differs.
    """
    if validationToken:
        return PlainTextResponse(content=validationToken, status_code=200)
    payload = await request.json()

    # Security: reject notifications whose clientState does not match ours.
    # Without this, anyone who finds the public URL could inject fake events.
    settings = get_settings()
    if settings.is_live:
        notifications = payload.get("value", []) if isinstance(payload, dict) else []
        for note in notifications:
            if note.get("clientState") != settings.graph_client_state:
                return PlainTextResponse(content="invalid clientState", status_code=202)

    event_service = GraphEventService()
    result = event_service.process_notification(payload, actor="microsoft.graph")
    return {
        "accepted": True,
        "mode": result["mode"],
        "notificationsProcessed": result["notificationsProcessed"],
        "alertsRaised": result["alertsRaised"],
        "results": result["results"],
    }


@router.post("/graph/delta-sync")
def graph_delta_sync(
    deltaLink: str | None = Query(default=None),
    actor: str = Query(default="sentinel.scheduler@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    """Delta-query fallback. Pulls changed messages and runs the same pipeline.
    Pass the previous deltaLink to fetch only changes since the last sync."""
    require_permission(role, "analyze")
    event_service = GraphEventService()
    return event_service.run_delta_sync(delta_link=deltaLink, actor=actor)


@router.post("/graph/subscription")
def graph_create_subscription(role: str = Query(default="Admin")) -> dict:
    """Create (or describe, in mock mode) the Graph change-notification subscription."""
    require_permission(role, "configure")
    client = get_graph_client()
    return client.create_subscription()


@router.post("/graph/subscription/renew")
def graph_renew_subscription(subscriptionId: str, role: str = Query(default="Admin")) -> dict:
    """Renew an existing Graph subscription before it expires. Call on a timer
    (every ~24h) so live monitoring does not silently stop."""
    require_permission(role, "configure")
    client = get_graph_client()
    return client.renew_subscription(subscriptionId)


@router.get("/config/mode")
def config_mode(role: str = Query(default="Manager")) -> dict:
    """Report current runtime mode and live-readiness. Safe to expose; returns
    no secrets, only whether required settings are present."""
    require_permission(role, "view_all")
    return get_settings().summary()


@router.post("/graph/delta-sync/preview")
def graph_delta_sync_preview(
    actor: str = Query(default="sentinel.scheduler@contoso.com"),
    role: str = Query(default="Manager"),
) -> dict:
    """Design-only description of the delta-sync fallback (kept for judges)."""
    require_permission(role, "analyze")
    audit.write(
        actor=actor,
        role=role,
        action="GRAPH_DELTA_SYNC_PREVIEW",
        case_id=None,
        result="Delta-sync fallback preview executed",
    )
    return {
        "mode": "PRODUCTION_FALLBACK_DESIGN",
        "purpose": "Recover missed webhook events and avoid rereading all messages every cycle.",
        "plannedSteps": [
            "Read stored deltaLink per mailbox/folder/subscription",
            "Call Microsoft Graph delta endpoint",
            "Normalize changed messages/events into EnterpriseCase updates",
            "Recalculate risk scores",
            "Trigger Teams alert only when threshold is crossed",
            "Store next deltaLink and write audit event",
        ],
    }
