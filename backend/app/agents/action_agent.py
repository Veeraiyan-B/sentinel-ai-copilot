from __future__ import annotations

from app.models.case_model import RiskAnalysis
from app.services.teams_service import build_teams_adaptive_card


class ActionAgent:
    """Decides what action artifact should be created.

    MVP returns a Teams Adaptive Card JSON payload. Production can send it via
    Microsoft Teams bot / Graph / workflow connector after permission checks.
    """

    def build_action(self, analysis: RiskAnalysis) -> dict:
        summary = {
            "caseId": analysis.caseId,
            "customer": analysis.customer,
            "riskScore": analysis.riskScore,
            "riskLevel": analysis.riskLevel,
            "confidence": analysis.confidence,
            "riskDelta": analysis.riskMovement.delta,
            "whatChanged": analysis.riskMovement.whatChanged,
            "businessImpact": analysis.businessImpactSummary.model_dump(),
            "ownerRecommendation": analysis.ownerRecommendation.model_dump(),
            "recommendation": analysis.recommendation,
        }
        if not analysis.alertRequired:
            return {
                "actionType": "DASHBOARD_ONLY",
                "summary": summary,
                "message": "Risk is below alert threshold. Keep it on dashboard monitoring.",
            }
        return {
            "actionType": "TEAMS_ALERT_CARD",
            "summary": summary,
            "payload": build_teams_adaptive_card(analysis),
            "requiresHumanApproval": analysis.humanApprovalRequired,
        }
