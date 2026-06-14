from __future__ import annotations

from typing import Any

from app.agents.action_agent import ActionAgent
from app.engine.risk_score_engine import score_case
from app.integrations.graph_adapter import GraphAdapter
from app.integrations.graph_client import GraphClient, get_graph_client
from app.services.audit_service import AuditService


class GraphEventService:
    """The wired event-driven path that backs the Microsoft real-time story.

    Flow (identical in mock and live; only the GraphClient differs):
      1. A Graph change notification arrives (or delta-sync runs).
      2. Resolve the changed message via the Graph client.
      3. Normalize it into an EnterpriseCase (GraphAdapter).
      4. Re-score risk.
      5. Build a Teams alert action only if the High/Critical threshold is crossed.
      6. Write an audit record either way.
    """

    def __init__(self, graph_client: GraphClient | None = None) -> None:
        self.graph = graph_client or get_graph_client()
        self.adapter = GraphAdapter()
        self.action_agent = ActionAgent()
        self.audit = AuditService()

    def process_notification(self, notification: dict[str, Any], actor: str = "microsoft.graph") -> dict[str, Any]:
        """Handle one Graph change-notification envelope (the {"value": [...]} shape)."""
        changes = notification.get("value", []) if isinstance(notification, dict) else []
        results = [self._process_one(change, actor) for change in changes]
        alerts = [r for r in results if r["wouldAlert"]]
        return {
            "mode": self.graph.describe()["mode"],
            "notificationsProcessed": len(results),
            "alertsRaised": len(alerts),
            "results": results,
        }

    def run_delta_sync(self, delta_link: str | None = None, actor: str = "sentinel.scheduler") -> dict[str, Any]:
        """Fallback path: pull changed messages via delta query and process them."""
        delta = self.graph.delta_messages(delta_link)
        messages = delta.get("value", [])
        results = [self._process_message(msg, actor) for msg in messages]
        self.audit.write(
            actor=actor,
            role="System",
            action="GRAPH_DELTA_SYNC_PROCESSED",
            case_id=None,
            result=f"Processed {len(results)} changed messages via delta query",
        )
        return {
            "mode": self.graph.describe()["mode"],
            "messagesProcessed": len(results),
            "alertsRaised": len([r for r in results if r["wouldAlert"]]),
            "nextDeltaLink": delta.get("@odata.deltaLink"),
            "results": results,
        }

    def _process_one(self, change: dict[str, Any], actor: str) -> dict[str, Any]:
        # A real notification carries a resource path; here we resolve to the
        # most recent message. In production, fetch the exact resource by id.
        recent = self.graph.list_recent_messages(top=1)
        message = recent[0] if recent else {"subject": change.get("resource", "Unknown"), "bodyPreview": ""}
        return self._process_message(message, actor)

    def _process_message(self, message: dict[str, Any], actor: str) -> dict[str, Any]:
        case = self.adapter.normalize_mail_signal(message)
        analysis = score_case(case)
        would_alert = analysis.alertRequired
        action = self.action_agent.build_action(analysis) if would_alert else {"actionType": "DASHBOARD_ONLY"}

        self.audit.write(
            actor=actor,
            role="System",
            action="GRAPH_EVENT_RISK_RECALCULATED",
            case_id=case.caseId,
            result=f"Risk {analysis.riskScore} ({analysis.riskLevel}); alert={would_alert}",
            details={
                "customer": case.customer,
                "riskScore": analysis.riskScore,
                "riskLevel": analysis.riskLevel,
                "signals": analysis.signals,
            },
        )
        return {
            "caseId": case.caseId,
            "customer": case.customer,
            "riskScore": analysis.riskScore,
            "riskLevel": analysis.riskLevel,
            "wouldAlert": would_alert,
            "action": action,
        }
