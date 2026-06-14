from __future__ import annotations

import pytest

from app.config import reload_settings
from app.integrations.graph_adapter import GraphAdapter
from app.engine.risk_score_engine import score_case
from app.services.graph_event_service import GraphEventService


@pytest.fixture(autouse=True)
def mock_mode(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "mock")
    reload_settings()
    yield
    reload_settings()


def test_escalation_email_scores_high():
    adapter = GraphAdapter()
    message = {
        "internetMessageId": "<BKG-10291@x.com>",
        "subject": "URGENT third follow-up, escalating to leadership, SLA breach today",
        "from": {"emailAddress": {"name": "OceanEdge Logistics"}},
        "bodyPreview": "This is our third follow-up. Unacceptable delay. Escalating.",
    }
    case = adapter.normalize_mail_signal(message)
    analysis = score_case(case)
    assert case.sentiment == "escalated"
    assert analysis.riskScore >= 70
    assert analysis.alertRequired is True


def test_neutral_email_does_not_alert():
    adapter = GraphAdapter()
    message = {
        "internetMessageId": "<BKG-11820@x.com>",
        "subject": "Thanks for the quick turnaround",
        "from": {"emailAddress": {"name": "BlueHarbor Imports"}},
        "bodyPreview": "All good on our side, appreciate the update.",
    }
    case = adapter.normalize_mail_signal(message)
    analysis = score_case(case)
    assert analysis.alertRequired is False


def test_webhook_notification_pipeline():
    service = GraphEventService()
    notification = {"value": [{"resource": "me/messages/AAMkAGI2-mock-0001", "changeType": "created"}]}
    result = service.process_notification(notification)
    assert result["notificationsProcessed"] == 1
    assert result["mode"] == "mock"
    assert "results" in result


def test_delta_sync_processes_then_empties():
    service = GraphEventService()
    first = service.run_delta_sync(None)
    assert first["messagesProcessed"] == 3
    assert first["nextDeltaLink"]
    assert first["alertsRaised"] >= 1
    second = service.run_delta_sync(first["nextDeltaLink"])
    assert second["messagesProcessed"] == 0
