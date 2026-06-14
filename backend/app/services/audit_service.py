from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from app.services.storage_service import get_storage


class AuditService:
    """Audit trail. Persists through the configured storage backend:
    file storage in dev/test, Cosmos DB in production. The interface is
    unchanged so all existing callers keep working."""

    def write(
        self,
        *,
        actor: str,
        role: str,
        action: str,
        case_id: str | None,
        result: str,
        details: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "actor": actor,
            "role": role,
            "action": action,
            "caseId": case_id,
            "result": result,
            "details": details or {},
        }
        get_storage().append_audit(record)
        return record

    def read_all(self, limit: int = 100) -> list[dict[str, Any]]:
        return get_storage().read_audit(limit=limit)
