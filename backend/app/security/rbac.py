from __future__ import annotations

from fastapi import HTTPException, status

ROLE_PERMISSIONS = {
    "Admin": {"analyze", "view_all", "view_audit", "approve_action", "configure"},
    "Manager": {"analyze", "view_all", "approve_action"},
    "OperationsUser": {"analyze", "view_assigned"},
    "ExecutiveViewer": {"view_all"},
    "Auditor": {"view_audit"},
}


def require_permission(role: str, permission: str) -> None:
    allowed = ROLE_PERMISSIONS.get(role, set())
    if permission not in allowed:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Role {role} does not have permission {permission}",
        )
