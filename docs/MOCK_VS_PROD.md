# Mock vs Production — What Runs Now, What Activates in Live Mode

This is the one file to read to understand exactly what is real, what is
simulated, and what you must supply to go live. Everything is controlled by a
single switch: `SENTINEL_MODE` in your environment (`mock` or `live`).

---

## The one switch

| `SENTINEL_MODE` | Network | Tenant needed | What happens |
|---|---|---|---|
| `mock` (default) | None | No | All Microsoft Graph + Entra calls served by deterministic in-process stubs. CI and demo run here. |
| `live` | Yes | Yes | Real Graph HTTP calls and real Entra JWT validation. Requires `MICROSOFT_*` settings. |

The code path is identical in both modes — only the injected client and the
auth source differ. That is why the offline tests give real confidence about
live behavior.

---

## Component-by-component mapping

| Capability | Mock mode (runs now, offline) | Live mode (activates with creds) | What you must supply |
|---|---|---|---|
| **Config** (`app/config.py`) | Reads `SENTINEL_MODE=mock`, no creds needed | Reads `MICROSOFT_*`, validates completeness | `.env` with live values |
| **Graph client** (`integrations/graph_client.py`) | `MockGraphClient` returns fixtures from `data/graph_mock_messages.json` | `LiveGraphClient` calls Graph v1.0 with app-only token | App registration + Graph API permissions (Mail.Read, etc.) + admin consent |
| **Mail → case** (`integrations/graph_adapter.py`) | Same normalizer; reads fixture messages | Same normalizer; reads real mailbox messages | Nothing — identical code |
| **Risk scoring** (`engine/risk_score_engine.py`) | Real, deterministic | Real, deterministic (identical) | Nothing — fully real already |
| **Webhook** (`POST /api/graph/webhook`) | Processes a posted notification body through the real pipeline | Same, triggered by actual Graph change notifications | Public HTTPS URL in `GRAPH_WEBHOOK_NOTIFICATION_URL`; create subscription |
| **Delta sync** (`POST /api/graph/delta-sync`) | Returns fixtures, then empty on 2nd call | Real Graph delta query with deltaLink | Nothing extra beyond Graph permissions |
| **Subscription** (`POST /api/graph/subscription`) | Returns a mock subscription object | Creates a real Graph subscription | Reachable webhook URL |
| **Auth** (`security/entra_auth.py`) | Trusts validated `role` query param (demo UX) | Requires Entra Bearer JWT; validates signature, issuer, audience; maps app roles | Entra app roles configured + clients send tokens |
| **Teams send** (`graph_client.send_teams_chat_message`) | Returns `delivered: false` with validated payload | Posts Adaptive Card via Graph | `TEAMS_TEAM_ID` + `TEAMS_CHANNEL_ID` or a workflow connector |
| **Audit log** (`services/audit_service.py`) | Writes local JSONL | Same; production should target Cosmos/Azure SQL | Optional DB binding |

---

## What is genuinely real in BOTH modes (no simulation)

- The risk scoring engine and all its explainability output.
- The mail-to-case normalization logic.
- The full event pipeline: notification → resolve → normalize → rescore → alert-if-threshold.
- The webhook validation handshake (echoes Graph's `validationToken`).
- The RBAC permission model.
- The Entra JWT validation logic (it runs; in mock mode it simply isn't the active auth source).

## What is simulated in mock mode only

- The *source* of Graph data (fixtures instead of a live mailbox).
- Actual delivery to Teams (payload is built and validated but not posted).
- The identity source (role param instead of a real signed token).

---

## Going live: the checklist

1. Create a Microsoft Entra ID app registration. Note tenant id, client id, client secret.
2. Add Microsoft Graph application permissions (e.g. `Mail.Read`); grant admin consent.
3. Define app roles (`Sentinel.Admin`, `Sentinel.Manager`, `Sentinel.Operations`, `Sentinel.Executive`, `Sentinel.Auditor`) and assign users.
4. Deploy the backend to a public HTTPS endpoint (Azure App Service or Container Apps).
5. Put secrets in Azure Key Vault; reference them as App Service settings (do not commit).
6. Populate `.env` (or app settings) from `.env.example`, set `SENTINEL_MODE=live`.
7. Call `POST /api/graph/subscription` to register the change-notification subscription.
8. Confirm `GET /api/config/mode` reports `liveReady: true`.
9. Run a real escalation email through the mailbox and watch the webhook raise an alert.

Until step 6, the system stays fully in mock mode and every test passes offline.
