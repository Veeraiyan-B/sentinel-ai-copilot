from __future__ import annotations

from app.models.case_model import RiskAnalysis


def build_teams_adaptive_card(analysis: RiskAnalysis) -> dict:
    movement = analysis.riskMovement
    business = analysis.businessImpactSummary
    owner = analysis.ownerRecommendation
    delta = "N/A" if movement.delta is None else f"{movement.delta:+d}"
    facts = [
        {"title": "Customer", "value": analysis.customer},
        {"title": "Case ID", "value": analysis.caseId},
        {"title": "Risk Score", "value": str(analysis.riskScore)},
        {"title": "Risk Movement", "value": f"{movement.previousScore} -> {movement.currentScore} ({delta})"},
        {"title": "Risk Level", "value": analysis.riskLevel},
        {"title": "Confidence", "value": f"{analysis.confidence}%"},
        {"title": "Customer Tier", "value": business.customerTier},
        {"title": "Revenue at Risk", "value": f"INR {business.revenueAtRisk:,}" if business.revenueAtRisk else "Not quantified"},
        {"title": "Recommended Owner", "value": owner.ownerRole},
        {"title": "Action Due", "value": owner.actionDue},
        {"title": "Customer Update Due", "value": owner.customerUpdateDue},
        {"title": "Human Approval", "value": "Required" if analysis.humanApprovalRequired else "Not Required"},
    ]
    signal_text = "\n".join(f"- {signal}" for signal in analysis.signals) or "No major signals."
    change_text = "\n".join(f"- {change}" for change in movement.whatChanged) or "No major change since last scan."
    return {
        "type": "AdaptiveCard",
        "version": "1.5",
        "body": [
            {
                "type": "TextBlock",
                "size": "Large",
                "weight": "Bolder",
                "text": "Sentinel AI - High Escalation Risk Detected",
            },
            {"type": "FactSet", "facts": facts},
            {"type": "TextBlock", "weight": "Bolder", "text": "What Changed Since Last Scan"},
            {"type": "TextBlock", "wrap": True, "text": change_text},
            {"type": "TextBlock", "weight": "Bolder", "text": "Detected Signals"},
            {"type": "TextBlock", "wrap": True, "text": signal_text},
            {"type": "TextBlock", "weight": "Bolder", "text": "Business Impact"},
            {"type": "TextBlock", "wrap": True, "text": business.impactStatement},
            {"type": "TextBlock", "weight": "Bolder", "text": "Recommended Action"},
            {"type": "TextBlock", "wrap": True, "text": analysis.recommendation},
        ],
        "actions": [
            {
                "type": "Action.Submit",
                "title": "Approve Reviewed Response",
                "data": {"action": "approve_response", "caseId": analysis.caseId},
            },
            {
                "type": "Action.Submit",
                "title": "Assign Owner",
                "data": {"action": "assign_owner", "caseId": analysis.caseId, "ownerRole": owner.ownerRole},
            },
            {
                "type": "Action.Submit",
                "title": "Mark Escalation Avoided",
                "data": {"action": "feedback", "caseId": analysis.caseId, "verdict": "escalation_avoided"},
            },
            {
                "type": "Action.Submit",
                "title": "View Details",
                "data": {"action": "view_details", "caseId": analysis.caseId},
            },
        ],
    }
