from __future__ import annotations

import os
from functools import lru_cache


def _get(name: str, default: str = "") -> str:
    value = os.environ.get(name, default)
    return value.strip() if isinstance(value, str) else value


class Settings:
    """Central configuration for Sentinel AI.

    The single most important value is SENTINEL_MODE:

      - "mock" (default): fully offline. No network, no tenant. All Graph and
        Entra calls are served by deterministic in-process stubs. This is what
        runs in CI and in the hackathon demo.

      - "live": activates the real Microsoft Graph + Microsoft Entra ID code
        paths. Requires the MICROSOFT_* values below to be populated, normally
        from environment variables or Azure Key Vault.

    Nothing else in the codebase should read os.environ directly for these
    values; everything goes through this object so behavior is consistent and
    testable.
    """

    def __init__(self) -> None:
        self.app_env: str = _get("APP_ENV", "local")
        self.mode: str = _get("SENTINEL_MODE", "mock").lower()

        # Microsoft Entra ID (app registration) values.
        self.tenant_id: str = _get("MICROSOFT_TENANT_ID")
        self.client_id: str = _get("MICROSOFT_CLIENT_ID")
        self.client_secret: str = _get("MICROSOFT_CLIENT_SECRET")

        # Audience the API expects in inbound JWTs. Defaults to api://<client_id>.
        self.api_audience: str = _get("MICROSOFT_API_AUDIENCE") or (
            f"api://{self.client_id}" if self.client_id else ""
        )

        # Graph webhook subscription settings.
        self.graph_webhook_url: str = _get("GRAPH_WEBHOOK_NOTIFICATION_URL")
        self.graph_client_state: str = _get("GRAPH_CLIENT_STATE", "sentinel-ai-client-state")
        self.graph_subscription_resource: str = _get(
            "GRAPH_SUBSCRIPTION_RESOURCE", "me/mailFolders('Inbox')/messages"
        )

        # Teams send (live, optional).
        self.teams_team_id: str = _get("TEAMS_TEAM_ID")
        self.teams_channel_id: str = _get("TEAMS_CHANNEL_ID")

        # Persistence backend: "file" (dev/test) or "cosmos" (prod).
        self.storage_backend: str = _get("STORAGE_BACKEND", "file").lower()
        self.cosmos_url: str = _get("COSMOS_URL")
        self.cosmos_key: str = _get("COSMOS_KEY")
        self.cosmos_database: str = _get("COSMOS_DATABASE", "sentinel-ai")

        # Azure OpenAI (optional, for richer explanations in production).
        self.azure_openai_endpoint: str = _get("AZURE_OPENAI_ENDPOINT")
        self.azure_openai_api_key: str = _get("AZURE_OPENAI_API_KEY")
        self.azure_openai_deployment: str = _get("AZURE_OPENAI_DEPLOYMENT")

        # Observability.
        self.appinsights_connection: str = _get("APPLICATIONINSIGHTS_CONNECTION_STRING")
        self.key_vault_url: str = _get("KEY_VAULT_URL")

    @property
    def is_live(self) -> bool:
        return self.mode == "live"

    @property
    def is_mock(self) -> bool:
        return not self.is_live

    def live_ready(self) -> tuple[bool, list[str]]:
        """Return (ready, missing) for live mode. Used by readiness endpoints."""
        required = {
            "MICROSOFT_TENANT_ID": self.tenant_id,
            "MICROSOFT_CLIENT_ID": self.client_id,
            "MICROSOFT_CLIENT_SECRET": self.client_secret,
        }
        missing = [name for name, value in required.items() if not value]
        return (not missing, missing)

    def summary(self) -> dict:
        ready, missing = self.live_ready()
        return {
            "mode": self.mode,
            "appEnv": self.app_env,
            "liveReady": ready if self.is_live else None,
            "missingForLive": missing,
            "tenantConfigured": bool(self.tenant_id),
            "audience": self.api_audience or None,
            "storageBackend": self.storage_backend,
            "cosmosConfigured": bool(self.cosmos_url and self.cosmos_key),
        }


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


def reload_settings() -> Settings:
    """Clear the cache and rebuild. Used in tests that flip env vars."""
    get_settings.cache_clear()
    return get_settings()
