# Real-Time Design

## MVP: Near Real-Time

The MVP uses a 15-minute scheduled scan.

Why this is correct:

- Easy to demo.
- Avoids dependency on tenant permissions.
- Works even if event subscriptions are unavailable.
- Reflects realistic enterprise operations where escalation prediction does not need millisecond latency.

## Alert rule

Alert only when:

```text
previous score < 70 and current score >= 70
```

or:

```text
previous level is not Critical and current level is Critical
```

This prevents repeated alert spam.

## Production: Event-Driven

Use Microsoft Graph change notifications/webhooks for Outlook and other Microsoft Graph resources.

## Production Fallback

Use Microsoft Graph delta query to recover missed changes and prevent gaps.

## Final Message

Sentinel AI is near real-time in the hackathon MVP and event-driven in production design.
