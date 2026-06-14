# Sentinel AI v0.7 - Submission Readiness Edition

## Purpose

v0.7 does not change the product scope. It strengthens the submission proof.

Sentinel AI is positioned as a Microsoft 365 enterprise agent that monitors scattered operational signals, detects escalation risk movement, explains what changed, and triggers governed Teams action.

## What v0.7 adds

- `/submission` judge/submission readiness page
- `/api/submission/readiness` scorecard
- `/api/submission/microsoft-alignment` challenge mapping
- `/api/submission/judge-demo` deterministic demo evidence
- `/api/submission/next-strong-steps` next implementation roadmap
- `scripts/validate_submission.py` local submission validator
- final Microsoft challenge response docs

## Why this matters

Judges need to see more than code. They need to see:

1. Real enterprise problem
2. Microsoft 365 alignment
3. Working agent workflow
4. Business value
5. Responsible AI
6. Security/governance thinking
7. Repeatable demo

v0.7 makes those points explicit and testable.

## Final demo path

1. Open `/submission`
2. Open `/presentation`
3. Open `/dashboard`
4. Reset demo state
5. Run 15-minute monitoring cycle
6. Show BKG-10291 risk movement from 58 to 87
7. Show what changed, revenue at risk, owner due time
8. Preview Teams alert
9. Approve action
10. Show audit logs

## Honest production boundary

The package is a hackathon MVP. Live production still requires:

- Microsoft 365 tenant permissions
- Microsoft Graph live mailbox connection
- Teams/M365 agent deployment
- Entra ID token validation
- Azure Key Vault binding
- Azure Monitor telemetry
- Database instead of JSON files

The production design and scaffolding are included, but these cannot be verified without the user's Microsoft/Azure tenant.
