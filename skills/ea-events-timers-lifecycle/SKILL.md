---
name: ea-events-timers-lifecycle
description: >-
  Senior MQL5 program threading and event model for EAs: per-program threads,
  indicator-thread sharing, OnTick queueing behavior, timers, and forbidden APIs.
---

# EA events, timers, lifecycle (senior)

## Threading model (reference)

| Program | Threading |
|---|---|
| EA / script / service | Own thread each |
| Indicators | **One shared thread per symbol** |

Infinite loop in an indicator blocks other indicators on that symbol. EA loops do not stop other programs but starve their own events.

## Event notes

- `OnTick`: while handling a tick, further ticks of that type are not queued the same way — design for coalesced price updates
- `OnTimer`: second or millisecond timers; kill on deinit
- Trade/book/chart/tester events: see specialized skills
- Libraries run with caller restrictions (indicator-only APIs still forbidden when called from EA)

## Trade permission is not optional

Before trading automation, check terminal + account + program permissions (see `trade-permission-guards`).

## Sources

`running.htm`, `event_fire.htm`, `event_handlers.htm`, `tradepermission.htm`, book 5.1 / 5.6 / 6.4.1 / 6.4.39
