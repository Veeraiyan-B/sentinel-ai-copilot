from __future__ import annotations

from typing import Any

from app.models.case_model import EnterpriseCase


class GraphAdapter:
    """Microsoft Graph integration boundary.

    MVP uses sample data. Production implementation should use Microsoft Graph
    mail, Teams, SharePoint, and change notification APIs here, then normalize
    raw events into EnterpriseCase objects.
    """

    def integration_status(self) -> dict[str, Any]:
        from app.config import get_settings

        settings = get_settings()
        ready, missing = settings.live_ready()
        return {
            "mode": settings.mode,
            "liveReady": ready if settings.is_live else None,
            "missingForLive": missing,
            "mvp": "Sample data plus 15-minute monitoring cycle",
            "production": [
                "Microsoft Graph change notifications for Outlook/Teams events",
                "Microsoft Graph delta query fallback for missed events",
                "Least-privilege Graph permissions through Entra ID",
            ],
            "webhookEndpoint": "/api/graph/webhook",
            "deltaSyncEndpoint": "/api/graph/delta-sync",
        }

    def normalize_mail_signal(self, message: dict[str, Any]) -> EnterpriseCase:
        """Normalize a Graph mail message into an EnterpriseCase.

        Deterministic content-based signal extraction. In production, enrich
        with ticket/ERP/SLA data keyed by the resolved case id before scoring;
        here we derive a defensible baseline from the message text alone so the
        end-to-end pipeline produces meaningful risk without external systems.
        """
        subject = str(message.get("subject", "Customer follow-up"))
        body_preview = str(message.get("bodyPreview", ""))
        sender = (
            message.get("from", {}).get("emailAddress", {}).get("name")
            or message.get("from", {}).get("emailAddress", {}).get("address")
            or "Unknown Customer"
        )
        text = f"{subject} {body_preview}".lower()

        escalate_words = ["escalate", "escalating", "leadership", "management intervention"]
        negative_words = ["urgent", "delay", "delayed", "unacceptable", "missed", "breach", "complaint", "frustrated"]
        followup_words = ["third follow", "3rd follow", "follow-up", "follow up", "again", "still waiting", "chasing"]

        if any(w in text for w in escalate_words):
            sentiment = "escalated"
        elif any(w in text for w in negative_words):
            sentiment = "negative"
        else:
            sentiment = "neutral"

        # Approximate follow-up count and response gap from language cues.
        email_count = 3 if ("third" in text or "3rd" in text) else (2 if any(w in text for w in followup_words) else 1)
        last_response_hours = 28 if any(w in text for w in followup_words + negative_words) else 4
        sla_breach_hours = 8 if ("sla" in text or "breach" in text or "today" in text) else 9999
        ticket_age_hours = 56 if email_count >= 3 else 12

        case_id = str(message.get("internetMessageId", subject))[:40].replace("<", "").replace(">", "")

        return EnterpriseCase(
            caseId=case_id,
            customer=sender,
            customerTier="Standard",
            emailCount=email_count,
            sentiment=sentiment,  # type: ignore[arg-type]
            lastResponseHours=last_response_hours,
            ticketAgeHours=ticket_age_hours,
            delayDays=3 if "delay" in text else 0,
            slaBreachHours=sla_breach_hours,
            ownerAssigned=False if sentiment in {"negative", "escalated"} else True,
            sourceSystems=["Microsoft Graph", "Outlook"],
            latestEvent=body_preview[:240],
            businessImpact="Escalation signal detected from Outlook email via Microsoft Graph",
            newSignalsSinceLastScan=[f"Graph mail event: {subject[:80]}"],
        )
