from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Protocol

from app.config import get_settings

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


class StorageBackend(Protocol):
    """One interface for both dev (file) and prod (Cosmos) persistence.

    Two logical collections are used by the app:
      - "state": a single document holding per-case last-known scores.
      - "audit": an append-only list of audit records.
    """

    def get_state(self) -> dict[str, Any]: ...
    def set_state(self, state: dict[str, Any]) -> None: ...
    def append_audit(self, record: dict[str, Any]) -> None: ...
    def read_audit(self, limit: int = 100) -> list[dict[str, Any]]: ...
    def describe(self) -> dict[str, Any]: ...


class FileStorage:
    """Local-disk backend. Used in mock/dev mode and for tests. Not for prod
    (ephemeral, single-instance, not concurrency-safe)."""

    def __init__(self) -> None:
        self.state_file = DATA_DIR / "state_store.json"
        self.audit_file = DATA_DIR / "audit_log.jsonl"

    def get_state(self) -> dict[str, Any]:
        if not self.state_file.exists():
            return {}
        with self.state_file.open("r", encoding="utf-8") as f:
            return json.load(f)

    def set_state(self, state: dict[str, Any]) -> None:
        with self.state_file.open("w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)

    def append_audit(self, record: dict[str, Any]) -> None:
        with self.audit_file.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    def read_audit(self, limit: int = 100) -> list[dict[str, Any]]:
        if not self.audit_file.exists():
            return []
        rows = []
        with self.audit_file.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        return rows[-limit:]

    def describe(self) -> dict[str, Any]:
        return {"backend": "FileStorage", "durable": False, "concurrencySafe": False}


class CosmosStorage:
    """Azure Cosmos DB backend for production.

    Durable, multi-instance safe. Uses the azure-cosmos SDK, imported lazily so
    dev/test never needs it. Two containers:
      - state container: one item id="monitoring-state"
      - audit container: one item per audit record (append-only)
    """

    STATE_ID = "monitoring-state"

    def __init__(self, settings=None) -> None:
        self.settings = settings or get_settings()
        missing = [
            name
            for name, val in {
                "COSMOS_URL": self.settings.cosmos_url,
                "COSMOS_KEY": self.settings.cosmos_key,
            }.items()
            if not val
        ]
        if missing:
            raise RuntimeError(
                "CosmosStorage requires " + ", ".join(missing) + ". Set these or use file storage."
            )
        self._client = None
        self._state_container = None
        self._audit_container = None

    def _containers(self):
        if self._client is not None:
            return
        from azure.cosmos import CosmosClient, PartitionKey  # lazy import

        self._client = CosmosClient(self.settings.cosmos_url, credential=self.settings.cosmos_key)
        db = self._client.create_database_if_not_exists(self.settings.cosmos_database)
        self._state_container = db.create_container_if_not_exists(
            id="state", partition_key=PartitionKey(path="/id")
        )
        self._audit_container = db.create_container_if_not_exists(
            id="audit", partition_key=PartitionKey(path="/caseId")
        )

    def get_state(self) -> dict[str, Any]:
        self._containers()
        from azure.cosmos import exceptions  # lazy

        try:
            item = self._state_container.read_item(item=self.STATE_ID, partition_key=self.STATE_ID)
            return item.get("state", {})
        except exceptions.CosmosResourceNotFoundError:
            return {}

    def set_state(self, state: dict[str, Any]) -> None:
        self._containers()
        self._state_container.upsert_item({"id": self.STATE_ID, "state": state})

    def append_audit(self, record: dict[str, Any]) -> None:
        self._containers()
        import uuid

        doc = dict(record)
        doc["id"] = str(uuid.uuid4())
        doc["caseId"] = record.get("caseId") or "none"
        self._audit_container.create_item(doc)

    def read_audit(self, limit: int = 100) -> list[dict[str, Any]]:
        self._containers()
        query = "SELECT * FROM c ORDER BY c.timestamp DESC OFFSET 0 LIMIT @limit"
        items = list(
            self._audit_container.query_items(
                query=query,
                parameters=[{"name": "@limit", "value": limit}],
                enable_cross_partition_query=True,
            )
        )
        return list(reversed(items))

    def describe(self) -> dict[str, Any]:
        return {"backend": "CosmosStorage", "durable": True, "concurrencySafe": True}


def get_storage() -> StorageBackend:
    """Factory. Cosmos when STORAGE_BACKEND=cosmos, else file."""
    settings = get_settings()
    if settings.storage_backend == "cosmos":
        return CosmosStorage(settings)
    return FileStorage()
