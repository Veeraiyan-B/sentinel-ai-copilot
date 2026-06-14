from __future__ import annotations

import pytest

from app.config import reload_settings
from app.services.storage_service import CosmosStorage, FileStorage, get_storage


@pytest.fixture(autouse=True)
def file_mode(monkeypatch):
    monkeypatch.setenv("SENTINEL_MODE", "mock")
    monkeypatch.setenv("STORAGE_BACKEND", "file")
    reload_settings()
    yield
    reload_settings()


def test_factory_returns_file_storage_by_default():
    storage = get_storage()
    assert isinstance(storage, FileStorage)
    assert storage.describe()["durable"] is False


def test_file_storage_state_roundtrip(tmp_path, monkeypatch):
    storage = FileStorage()
    storage.state_file = tmp_path / "state.json"
    storage.set_state({"BKG-1": {"score": 87}})
    assert storage.get_state()["BKG-1"]["score"] == 87


def test_file_storage_audit_append(tmp_path):
    storage = FileStorage()
    storage.audit_file = tmp_path / "audit.jsonl"
    storage.append_audit({"action": "TEST", "caseId": "BKG-1"})
    storage.append_audit({"action": "TEST2", "caseId": "BKG-2"})
    rows = storage.read_audit()
    assert len(rows) == 2
    assert rows[-1]["action"] == "TEST2"


def test_cosmos_storage_refuses_without_config(monkeypatch):
    monkeypatch.setenv("STORAGE_BACKEND", "cosmos")
    monkeypatch.delenv("COSMOS_URL", raising=False)
    monkeypatch.delenv("COSMOS_KEY", raising=False)
    reload_settings()
    with pytest.raises(RuntimeError) as exc:
        CosmosStorage()
    assert "COSMOS_URL" in str(exc.value)
