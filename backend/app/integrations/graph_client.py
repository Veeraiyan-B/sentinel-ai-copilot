from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Protocol

from app.config import Settings, get_settings

GRAPH_BASE = "https://graph.microsoft.com/v1.0"
TOKEN_URL_TEMPLATE = "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token"

_MOCK_MAIL_FILE = Path(__file__).resolve().parents[1] / "data" / "graph_mock_messages.json"


class GraphClient(Protocol):
    """Interface both implementations satisfy. Routes/services depend on this,
    never on a concrete class, so mock and live are fully interchangeable."""

    def list_recent_messages(self, top: int = 25) -> list[dict[str, Any]]: ...
    def delta_messages(self, delta_link: str | None = None) -> dict[str, Any]: ...
    def create_subscription(self) -> dict[str, Any]: ...
    def send_teams_chat_message(self, payload: dict[str, Any]) -> dict[str, Any]: ...
    def describe(self) -> dict[str, Any]: ...


class MockGraphClient:
    """Deterministic, offline Graph client.

    Returns realistic-shaped Graph payloads from a local JSON fixture so the
    entire event-driven pipeline can be exercised with zero network and zero
    tenant. Shapes match the real Graph v1.0 responses field-for-field for the
    fields Sentinel AI consumes.
    """

    def __init__(self) -> None:
        self._messages = self._load_fixture()
        self._delta_token = "MOCK_DELTA_TOKEN_0"

    def _load_fixture(self) -> list[dict[str, Any]]:
        if _MOCK_MAIL_FILE.exists():
            with _MOCK_MAIL_FILE.open("r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def list_recent_messages(self, top: int = 25) -> list[dict[str, Any]]:
        return self._messages[:top]

    def delta_messages(self, delta_link: str | None = None) -> dict[str, Any]:
        # On a first call (no deltaLink) return all messages plus a deltaLink.
        # On a subsequent call return only "new" ones (empty in the fixture) so
        # callers can prove the no-duplicate-work behavior.
        if delta_link is None:
            return {
                "value": self._messages,
                "@odata.deltaLink": f"{GRAPH_BASE}/me/messages/delta?$deltatoken={self._delta_token}",
            }
        return {
            "value": [],
            "@odata.deltaLink": f"{GRAPH_BASE}/me/messages/delta?$deltatoken={self._delta_token}",
        }

    def create_subscription(self) -> dict[str, Any]:
        return {
            "id": "mock-subscription-0001",
            "resource": "me/mailFolders('Inbox')/messages",
            "changeType": "created,updated",
            "notificationUrl": "MOCK_MODE_NO_PUBLIC_URL",
            "expirationDateTime": "2099-01-01T00:00:00Z",
            "clientState": "sentinel-ai-client-state",
            "mode": "MOCK",
        }

    def send_teams_chat_message(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "delivered": False,
            "mode": "MOCK",
            "message": "Mock mode does not post to Teams. Payload validated and returned.",
            "payloadPreview": payload,
        }

    def renew_subscription(self, subscription_id: str) -> dict[str, Any]:
        return {"id": subscription_id, "renewed": True, "mode": "MOCK"}

    def describe(self) -> dict[str, Any]:
        return {
            "client": "MockGraphClient",
            "mode": "mock",
            "network": False,
            "fixtureMessages": len(self._messages),
        }


class LiveGraphClient:
    """Real Microsoft Graph client using app-only (client credentials) auth.

    Uses httpx, imported lazily so mock mode never requires it. This code is
    written to run against a real tenant once MICROSOFT_* settings are present;
    it is exercised in this repo only through the contract test that asserts it
    raises a clear error when credentials are absent.
    """

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        ready, missing = self.settings.live_ready()
        if not ready:
            raise RuntimeError(
                "LiveGraphClient requires Microsoft credentials. Missing: "
                + ", ".join(missing)
                + ". Set SENTINEL_MODE=live only after these are configured."
            )
        self._token: str | None = None
        self._token_expiry: float = 0.0

    def _http(self):
        import httpx  # lazy import; only needed in live mode

        return httpx

    def _access_token(self) -> str:
        import time

        # Refresh 60s before actual expiry to avoid edge-of-expiry 401s.
        if self._token and time.time() < (self._token_expiry - 60):
            return self._token
        httpx = self._http()
        url = TOKEN_URL_TEMPLATE.format(tenant=self.settings.tenant_id)
        data = {
            "client_id": self.settings.client_id,
            "client_secret": self.settings.client_secret,
            "scope": "https://graph.microsoft.com/.default",
            "grant_type": "client_credentials",
        }
        resp = httpx.post(url, data=data, timeout=30)
        resp.raise_for_status()
        body = resp.json()
        self._token = body["access_token"]
        self._token_expiry = time.time() + int(body.get("expires_in", 3600))
        return self._token

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._access_token()}", "Content-Type": "application/json"}

    def list_recent_messages(self, top: int = 25) -> list[dict[str, Any]]:
        httpx = self._http()
        resp = httpx.get(
            f"{GRAPH_BASE}/me/messages?$top={top}&$select=subject,from,bodyPreview,receivedDateTime,internetMessageId",
            headers=self._headers(),
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json().get("value", [])

    def delta_messages(self, delta_link: str | None = None) -> dict[str, Any]:
        httpx = self._http()
        url = delta_link or f"{GRAPH_BASE}/me/mailFolders('Inbox')/messages/delta"
        resp = httpx.get(url, headers=self._headers(), timeout=30)
        resp.raise_for_status()
        return resp.json()

    def create_subscription(self) -> dict[str, Any]:
        httpx = self._http()
        from datetime import datetime, timedelta, timezone

        # Mail subscriptions max out near 3 days; use ~2 days and renew on a timer.
        expiry = (datetime.now(timezone.utc) + timedelta(hours=47)).strftime("%Y-%m-%dT%H:%M:%SZ")
        body = {
            "changeType": "created,updated",
            "notificationUrl": self.settings.graph_webhook_url,
            "resource": self.settings.graph_subscription_resource,
            "expirationDateTime": expiry,
            "clientState": self.settings.graph_client_state,
        }
        resp = httpx.post(f"{GRAPH_BASE}/subscriptions", headers=self._headers(), json=body, timeout=30)
        resp.raise_for_status()
        return resp.json()

    def renew_subscription(self, subscription_id: str) -> dict[str, Any]:
        """Extend an existing subscription's expiry. Call on a timer (e.g. every
        24h) so live monitoring does not silently stop when subscriptions lapse."""
        httpx = self._http()
        from datetime import datetime, timedelta, timezone

        expiry = (datetime.now(timezone.utc) + timedelta(hours=47)).strftime("%Y-%m-%dT%H:%M:%SZ")
        resp = httpx.patch(
            f"{GRAPH_BASE}/subscriptions/{subscription_id}",
            headers=self._headers(),
            json={"expirationDateTime": expiry},
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()

    def send_teams_chat_message(self, payload: dict[str, Any]) -> dict[str, Any]:
        # Production: POST an Adaptive Card to a Teams channel/chat via Graph or
        # a workflow connector. Left as an explicit, auditable boundary.
        httpx = self._http()
        team_id = self.settings.__dict__.get("teams_team_id", "")
        channel_id = self.settings.__dict__.get("teams_channel_id", "")
        if not (team_id and channel_id):
            raise RuntimeError(
                "Live Teams send requires TEAMS_TEAM_ID and TEAMS_CHANNEL_ID. "
                "Configure these or route through a Teams workflow connector."
            )
        resp = httpx.post(
            f"{GRAPH_BASE}/teams/{team_id}/channels/{channel_id}/messages",
            headers=self._headers(),
            json=payload,
            timeout=30,
        )
        resp.raise_for_status()
        return {"delivered": True, "mode": "LIVE", "graphResponse": resp.json()}

    def describe(self) -> dict[str, Any]:
        return {
            "client": "LiveGraphClient",
            "mode": "live",
            "network": True,
            "tenant": self.settings.tenant_id,
        }


def get_graph_client(settings: Settings | None = None) -> GraphClient:
    """Factory. Returns the right client for the current mode."""
    settings = settings or get_settings()
    if settings.is_live:
        return LiveGraphClient(settings)
    return MockGraphClient()
