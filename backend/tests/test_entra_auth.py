from __future__ import annotations

import pytest
from fastapi import HTTPException

from app.config import reload_settings
from app.security.entra_auth import _roles_from_claims, resolve_principal


def test_mock_mode_uses_role_param(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "mock")
    reload_settings()
    principal = resolve_principal(role="Manager", authorization=None)
    assert principal.role == "Manager"
    assert principal.source == "role-param"


def test_mock_mode_rejects_unknown_role(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "mock")
    reload_settings()
    with pytest.raises(HTTPException) as exc:
        resolve_principal(role="Intruder", authorization=None)
    assert exc.value.status_code == 403


def test_live_mode_requires_bearer_token(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "live")
    monkeypatch.setenv("MICROSOFT_TENANT_ID", "t")
    monkeypatch.setenv("MICROSOFT_CLIENT_ID", "c")
    monkeypatch.setenv("MICROSOFT_CLIENT_SECRET", "s")
    reload_settings()
    with pytest.raises(HTTPException) as exc:
        resolve_principal(role="Manager", authorization=None)
    assert exc.value.status_code == 401


def test_app_role_mapping_picks_highest_privilege():
    assert _roles_from_claims({"roles": ["Sentinel.Manager", "Sentinel.Admin"]}) == "Admin"
    assert _roles_from_claims({"roles": ["Sentinel.Operations"]}) == "OperationsUser"
    assert _roles_from_claims({"roles": ["Sentinel.Auditor"]}) == "Auditor"


def test_app_role_mapping_rejects_unknown():
    with pytest.raises(HTTPException) as exc:
        _roles_from_claims({"roles": ["SomeOtherApp.Role"]})
    assert exc.value.status_code == 403
