from __future__ import annotations

from app.agents.action_agent import ActionAgent
from app.engine.risk_score_engine import score_case
from app.models.case_model import EnterpriseCase, TimelineEvent


class RealtimeEventService:
    """Simulates how a Microsoft Graph event changes risk in production mode."""

    def __init__(self) -> None:
        self.action_agent = ActionAgent()

    def simulate(self, case: EnterpriseCase, event_type: str = "customer_followup") -> dict:
        before = score_case(case)
        updated = self._apply_event(case, event_type, before.riskScore)
        after = score_case(updated)
        would_alert = after.alertRequired and (before.riskScore < 70 <= after.riskScore or after.riskLevel == "Critical")
        return {
            "mode": "PRODUCTION_REAL_TIME_EVENT_SIMULATION",
            "eventType": event_type,
            "caseId": case.caseId,
            "customer": case.customer,
            "graphFlow": [
                "Microsoft Graph webhook receives a changed Outlook/Teams event",
                "Sentinel AI resolves the event to an enterprise case",
                "Risk is recalculated from updated case context",
                "Teams alert is generated only if the High/Critical threshold is crossed",
                "Audit log records the event and decision",
            ],
            "before": before.model_dump(),
            "updatedCase": updated.model_dump(),
            "after": after.model_dump(),
            "riskDelta": after.riskScore - before.riskScore,
            "wouldTriggerTeamsAlert": would_alert,
            "action": self.action_agent.build_action(after) if would_alert else {"actionType": "DASHBOARD_ONLY"},
        }

    def _apply_event(self, case: EnterpriseCase, event_type: str, previous_score: int) -> EnterpriseCase:
        timeline = list(case.timeline)
        if event_type == "leadership_escalation":
            timeline.append(TimelineEvent(time="Realtime event", source="Outlook", event="Customer copied leadership and requested management intervention."))
            return case.model_copy(update={
                "emailCount": max(case.emailCount + 2, 5),
                "sentiment": "escalated",
                "lastResponseHours": max(case.lastResponseHours, 36),
                "ticketAgeHours": max(case.ticketAgeHours + 8, 64),
                "slaBreachHours": min(case.slaBreachHours, 4),
                "ownerAssigned": False,
                "previousRiskScore": previous_score,
                "sourceSystems": sorted(set(case.sourceSystems + ["Outlook", "Teams"])),
                "latestEvent": "Realtime event: customer leadership copied on escalation email.",
                "newSignalsSinceLastScan": [
                    "Graph webhook received leadership escalation email",
                    "Escalated sentiment detected",
                    "SLA breach window reduced to 4 hours",
                    "Ownership gap detected during real-time recalculation",
                ],
                "timeline": timeline,
            })

        if event_type == "owner_assigned":
            timeline.append(TimelineEvent(time="Realtime event", source="Ticketing", event="Owner assigned after Teams alert."))
            return case.model_copy(update={
                "ownerAssigned": True,
                "currentOwner": case.recommendedOwnerRole or "Operations Manager",
                "previousRiskScore": previous_score,
                "newSignalsSinceLastScan": ["Ticket owner assigned after Teams alert"],
                "timeline": timeline,
            })

        if event_type == "customer_response_sent":
            timeline.append(TimelineEvent(time="Realtime event", source="Outlook", event="Reviewed customer update was sent."))
            return case.model_copy(update={
                "lastResponseHours": 1,
                "sentiment": "neutral",
                "previousRiskScore": previous_score,
                "newSignalsSinceLastScan": ["Reviewed customer update sent from approved action"],
                "timeline": timeline,
            })

        # Default event: a new customer follow-up arrives.
        timeline.append(TimelineEvent(time="Realtime event", source="Outlook", event="New customer follow-up arrived and was mapped to the case."))
        return case.model_copy(update={
            "emailCount": max(case.emailCount + 1, 3),
            "sentiment": "negative" if case.sentiment != "escalated" else "escalated",
            "lastResponseHours": max(case.lastResponseHours, 28),
            "ticketAgeHours": max(case.ticketAgeHours + 4, 48),
            "slaBreachHours": min(case.slaBreachHours, 12),
            "previousRiskScore": previous_score,
            "sourceSystems": sorted(set(case.sourceSystems + ["Outlook"])),
            "latestEvent": "Realtime event: new customer follow-up received from Outlook.",
            "newSignalsSinceLastScan": [
                "Graph webhook received a new customer follow-up",
                "Customer follow-up count crossed alert threshold",
                "No response window is now at least 28 hours",
            ],
            "timeline": timeline,
        })
