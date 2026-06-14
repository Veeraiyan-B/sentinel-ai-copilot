# Production Readiness Status (v0.10)

## Blockers from v0.9 review — ALL FIXED
1. Durable persistence: Cosmos DB backend added (StorageBackend abstraction).
   File storage kept for dev/test. Audit + monitoring state both go through it.
2. Webhook security: /api/graph/webhook now validates clientState in live mode;
   spoofed notifications are rejected.
3. Subscription renewal: create_subscription uses correct ~47h expiry;
   /api/graph/subscription/renew + renew_subscription() added.
4. Token refresh: LiveGraphClient tracks expires_in and refreshes 60s early.

## Other hardening done
- CORS now configurable via ALLOWED_ORIGINS (was hardcoded "*").
- .env in .gitignore.
- 25/25 tests pass offline.

## Still recommended before heavy production load (not blockers for a pilot)
- Make webhook processing async (Graph wants a response in <3s); enqueue under load.
- Resolve each notification to its specific changed resource by id (currently
  resolves to most-recent message; fine for pilot/single-mailbox).
- Move secrets to Azure Key Vault references.
- Add Application Insights for monitoring.
- Schedule subscription renewal automatically (Logic App / cron every 24h).

## Verdict
Ready for a controlled pilot / single-mailbox production once Cosmos + Entra are
configured and SENTINEL_MODE=live. For org-wide high-volume use, complete the
"still recommended" list first.
