from __future__ import annotations

import importlib

from app.config import reload_settings


def _set_mode(monkeypatch, mode: str, with_creds: bool = False):
    monkeypatch.setenv("SENTINEL_MODE", mode)
    if with_creds:
        monkeypatch.setenv("MICROSOFT_TENANT_ID", "tenant-test")
        monkeypatch.setenv("MICROSOFT_CLIENT_ID", "client-test")
        monkeypatch.setenv("MICROSOFT_CLIENT_SECRET", "secret-test")
    else:
        monkeypatch.delenv("MICROSOFT_TENANT_ID", raising=False)
        monkeypatch.delenv("MICROSOFT_CLIENT_ID", raising=False)
        monkeypatch.delenv("MICROSOFT_CLIENT_SECRET", raising=False)
    return reload_settings()


def test_default_mode_is_mock(monkeypatch):
    monkeypatch.delenv("SENTINEL_MODE", raising=False)
    s = reload_settings()
    assert s.is_mock is True
    assert s.is_live is False


def test_live_mode_reports_missing_creds(monkeypatch):
    s = _set_mode(monkeypatch, "live", with_creds=False)
    ready, missing = s.live_ready()
    assert ready is False
    assert "MICROSOFT_TENANT_ID" in missing


def test_live_mode_ready_with_creds(monkeypatch):
    s = _set_mode(monkeypatch, "live", with_creds=True)
    ready, missing = s.live_ready()
    assert ready is True
    assert missing == []
    assert s.api_audience == "api://client-test"


def test_summary_exposes_no_secrets(monkeypatch):
    s = _set_mode(monkeypatch, "live", with_creds=True)
    summary = s.summary()
    assert "secret-test" not in str(summary)
    assert summary["mode"] == "live"
