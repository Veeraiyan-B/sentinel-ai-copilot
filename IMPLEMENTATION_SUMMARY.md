# v0.9 End-to-End Microsoft Implementation — Summary

This build turns the v0.8 scaffold into a real, feature-flagged Microsoft
integration. Mock mode runs fully offline (all tests pass with no network/tenant);
live mode activates real Microsoft Graph + Entra ID code with credentials.

## New files
- `backend/app/config.py` — central settings; the SENTINEL_MODE switch.
- `backend/app/integrations/graph_client.py` — MockGraphClient + LiveGraphClient behind one interface.
- `backend/app/services/graph_event_service.py` — wired notification→case→rescore→alert pipeline.
- `backend/app/security/entra_auth.py` — real Entra JWT validation; role-param fallback in mock.
- `backend/app/data/graph_mock_messages.json` — realistic Graph mail fixtures.
- `backend/tests/test_config_mode.py`, `test_graph_client.py`, `test_graph_event_pipeline.py`, `test_entra_auth.py`
- `docs/MOCK_VS_PROD.md` — the read-and-map mock-vs-production reference.

## Changed files
- `backend/app/integrations/graph_adapter.py` — real content-based signal extraction; mode-aware status.
- `backend/app/api/routes.py` — deduplicated imports; wired /graph/webhook, /graph/delta-sync, new /graph/subscription and /config/mode.
- `backend/requirements.txt` — adds httpx (already present) and PyJWT[crypto]; annotated.
- `.env.example` — full live-mode configuration with comments.

## Verified locally
- 21/21 tests pass (3 original engine tests + 18 new).
- End-to-end mock pipeline: escalation email -> 90 Critical -> alert; neutral -> no alert.
- Delta-sync returns 3 then 0 (no duplicate work).
- Auth: mock uses role param; live requires Bearer token (401 without); unknown roles rejected.
- LiveGraphClient refuses to start without credentials (clear error).

## To run
    cd backend
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python -m pytest -q          # all green in mock mode
    uvicorn main:app --reload

## To go live
See docs/MOCK_VS_PROD.md — set SENTINEL_MODE=live and supply MICROSOFT_* values.
