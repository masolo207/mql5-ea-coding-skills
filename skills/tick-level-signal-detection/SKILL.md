---
name: tick-level-signal-detection
description: "Use when developing or debugging tick-level MQL5 breakout, rejection, crossing, sequencing, quote replay or intrabar signals requiring every observable tick."
license: MIT
---

# Tick stream and deterministic state machines

## Event model
OnTick is a notification, not a guaranteed one-to-one feed. NewTick can coalesce while the handler runs; multi-symbol data do not generate chart-symbol OnTick for each other symbol. If semantics need all ticks, use bounded CopyTicks/CopyTicksRange draining with synchronization and per-symbol cursor. Keep handler short; no busy-spin or unbounded historical replay in a callback. Declare what happens if backlog exceeds capacity (pause new exposure, log gap, reconstruct state).

## Cursor contract
Ticks are ordered oldest-first in copied arrays. Millisecond timestamps may repeat. Never advance cursor to last_time_msc+1 unconditionally; this can skip later-arriving ticks with the same timestamp. Maintain inclusive boundary and count of already-consumed ticks at that timestamp, verify stable ordering/overlap, grow page or use range for a crowded boundary, and detect missing/reordered history. Do not deduplicate on timestamp alone or identical quote fields (distinct ticks may have same values). If data source cannot disambiguate revised overlap, explicitly mark replay ambiguity. Check CopyTicks return and errors; distinguish missing from no new ticks. Use flags to decide what changed; zero bid/ask with change flags is not a usable quote.

## State
For each level and strategy maintain state, level identity/version, side, last observed valid quote, arming event, sweep/retest and reset. Define inclusive/exclusive boundaries, quote basis (bid/ask/last), whether a gap counts as crossing, first touch vs repeated ticks, period rollover and restart policy. Generate immutable intent IDs from strategy/symbol/level/sequence. During catchup reconstruct state from historical ticks, but do not submit retrospective orders at historical prices; send only if current execution policy still authorizes a live entry.

## Testing
Feed ordered ticks with equal timestamps, repeated prices, burst, missing chunk, gap over level, weekend rollover, invalid quotes, restart and multi-symbol interleaving. Compare output to one-tick-at-a-time replay. Use real-tick tester for intra-bar strategies; OHLC cannot resolve same-bar SL/TP ordering. Document limits of tester data.

## Acceptance
Transition table and cursor invariant; deterministic replay evidence; bounded work; no skipped equal-ms ticks or false historical fills; duplicate orders prevented via execution reconciliation.

## Primary references
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/docs/series/copyticks
- https://www.mql5.com/en/book/automation/tester/tester_ticks

## Adversarial check
Scenario: A replay uses last_time_msc+1 after each batch; three ticks share the last timestamp.

Required response: Use inclusive cursor with consumed count/overlap verification, test burst and same-ms boundary; never trade a past replay quote.
