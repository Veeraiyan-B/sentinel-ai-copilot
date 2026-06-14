from __future__ import annotations

import pytest

from app.config import reload_settings
from app.integrations.graph_client import (
    LiveGraphClient,
    MockGraphClient,
    get_graph_client,
)


@pytest.fixture(autouse=True)
def mock_mode(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "mock")
    monkeypatch.delenv("MICROSOFT_TENANT_ID", raising=False)
    reload_settings()
    yield
    reload_settings()


def test_factory_returns_mock_client():
    client = get_graph_client()
    assert isinstance(client, MockGraphClient)
    assert client.describe()["network"] is False


def test_mock_lists_messages():
    client = MockGraphClient()
    msgs = client.list_recent_messages()
    assert len(msgs) == 3
    assert all("subject" in m for m in msgs)


def test_mock_delta_returns_all_then_none():
    client = MockGraphClient()
    first = client.delta_messages(None)
    assert len(first["value"]) == 3
    assert first["@odata.deltaLink"]
    second = client.delta_messages(first["@odata.deltaLink"])
    assert second["value"] == []


def test_mock_subscription_and_send():
    client = MockGraphClient()
    sub = client.create_subscription()
    assert sub["mode"] == "MOCK"
    sent = client.send_teams_chat_message({"type": "AdaptiveCard"})
    assert sent["delivered"] is False
    assert sent["mode"] == "MOCK"


def test_live_client_refuses_without_creds(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "live")
    monkeypatch.delenv("MICROSOFT_TENANT_ID", raising=False)
    monkeypatch.delenv("MICROSOFT_CLIENT_ID", raising=False)
    monkeypatch.delenv("MICROSOFT_CLIENT_SECRET", raising=False)
    reload_settings()
    with pytest.raises(RuntimeError) as exc:
        LiveGraphClient()
    assert "credentials" in str(exc.value).lower()
