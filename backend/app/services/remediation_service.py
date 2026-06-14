from __future__ import annotations

from app.models.case_model import EnterpriseCase, TimelineEvent
from app.engine.risk_score_engine import score_case


class RemediationService:
    """Simulates the business value after a human-approved action.

    This is intentionally deterministic for the hackathon demo. It shows the
    closed-loop enterprise workflow: detect risk -> approve action -> reduce risk.
    Production would replace this preview with real ticket/customer update events.
    """

    def remediation_preview(self, case: EnterpriseCase, profile: str = "manager_recovery") -> dict:
        before = score_case(case)
        updated = self._apply_profile(case, profile, before.riskScore)
        after = score_case(updated)
        reduction = before.riskScore - after.riskScore
        return {
            "caseId": case.caseId,
            "customer": case.customer,
            "profile": profile,
            "closedLoopValue": "Risk is detected, action is approved by a human, and expected risk reduction is calculated before execution.",
            "before": before.model_dump(),
            "after": after.model_dump(),
            "riskReducedBy": reduction,
            "businessOutcome": self._business_outcome(before.riskScore, after.riskScore, reduction),
            "recommendedHumanActions": [
                "Assign accountable owner",
                "Send reviewed customer update",
                "Confirm recovery plan in ticket/ERP",
                "Monitor next 15-minute cycle until risk stays below High",
            ],
            "microsoftWorkflowFit": [
                "Teams alert informs the manager",
                "Manager approves the proposed action",
                "Ticket/ERP update becomes the next enterprise signal",
                "Audit log records the approval and expected risk reduction",
            ],
        }

    def _apply_profile(self, case: EnterpriseCase, profile: str, previous_score: int) -> EnterpriseCase:
        timeline = list(case.timeline)
        if profile == "owner_assigned_only":
            timeline.append(
                TimelineEvent(
                    time="After approval",
                    source="Teams / Ticketing",
                    event="Manager assigned an accountable owner from the Teams alert.",
                )
            )
            return case.model_copy(
                update={
                    "ownerAssigned": True,
                    "currentOwner": case.recommendedOwnerRole or "Operations Manager",
                    "previousRiskScore": previous_score,
                    "newSignalsSinceLastScan": [
                        "Human-approved action assigned an accountable owner",
                        "Ownership gap removed from the risk model",
                    ],
                    "timeline": timeline,
                }
            )

        # Default: manager recovery profile. It represents the expected state after
        # the manager approves owner assignment and a reviewed customer update.
        timeline.append(
            TimelineEvent(
                time="After approval",
                source="Teams / Outlook / Ticketing",
                event="Owner assigned and reviewed customer update sent; SLA recovery plan recorded.",
            )
        )
        return case.model_copy(
            update={
                "ownerAssigned": True,
                "currentOwner": case.recommendedOwnerRole or "Operations Manager",
                "sentiment": "neutral",
                "lastResponseHours": min(case.lastResponseHours, 1),
                "delayDays": max(case.delayDays - 2, 0),
                "slaBreachHours": max(case.slaBreachHours, 24),
                "previousRiskScore": previous_score,
                "newSignalsSinceLastScan": [
                    "Human-approved recovery action completed",
                    "Accountable owner assigned",
                    "Reviewed customer update sent",
                    "SLA recovery window improved to at least 24 hours",
                ],
                "businessImpact": "Escalation risk reduced after approved recovery action",
                "timeline": timeline,
            }
        )

    @staticmethod
    def _business_outcome(before_score: int, after_score: int, reduction: int) -> dict:
        avoided = before_score >= 70 and after_score < 70
        return {
            "escalationAvoidedCandidate": avoided,
            "beforeRiskScore": before_score,
            "afterRiskScore": after_score,
            "riskReduction": reduction,
            "outcomeStatement": (
                "Risk dropped below the High threshold after the approved action. This is an escalation-prevention candidate."
                if avoided
                else "Risk reduced, but the case still needs monitoring until it stays below High."
            ),
        }
