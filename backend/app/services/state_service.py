from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.services.storage_service import get_storage

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
INITIAL_STATE_FILE = DATA_DIR / "initial_state_store.json"


class StateService:
    """Monitoring state, persisted through the configured storage backend.

    The monitoring cycle stores the last known score per case; alerts fire only
    when a case crosses the High/Critical threshold. reset_to_initial seeds the
    state from the bundled initial snapshot (used for repeatable demos)."""

    def read_state(self) -> dict[str, Any]:
        return get_storage().get_state()

    def reset_to_initial(self) -> dict[str, Any]:
        if not INITIAL_STATE_FILE.exists():
            raise FileNotFoundError("initial_state_store.json is missing")
        with INITIAL_STATE_FILE.open("r", encoding="utf-8") as f:
            initial = json.load(f)
        get_storage().set_state(initial)
        return initial

    def clear_state(self) -> dict[str, Any]:
        get_storage().set_state({})
        return {}
