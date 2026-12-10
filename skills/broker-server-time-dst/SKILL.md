---
name: broker-server-time-dst
description: "Use when implementing MQL5 sessions, broker opens, daylight-saving conversions, calendar times, prop-firm day resets or comparing timestamps across live and tester."
license: MIT
---

# Clocks, sessions and historical offsets

## Choose the clock intentionally
- Broker-native candle opens: read actual iTime/iOpen or CopyRates for D1/W1/MN1; do not derive weekly/monthly bars by modulo arithmetic. Check history readiness and bar identity. A native open is not necessarily UTC midnight or first tradable quote after a holiday.
- TimeCurrent is quote-server time; in OnTimer it may be the last quote of any Market Watch symbol, not a continuously advancing clock. TimeTradeServer is terminal-estimated and depends on host time; in tester it equals TimeCurrent. TimeGMT is derived from host local time in live, and tester collapses GMT/server/local distinctions. Do not infer historical broker UTC offset from their difference in a test.
- For named civil timezone (e.g. America/New_York), define an explicit versioned broker-offset timeline and timezone rules for historical period. Python zoneinfo can convert known UTC to IANA zones; it cannot guess the broker clock. Record ambiguous/nonexistent DST times; use UTC instants for joins. Current offset is not a historical schedule.
- SymbolInfoSessionTrade enumerates sessions by weekday/index; returned date part is not the calendar date. Handle overnight intervals, multiple sessions, holidays and actual quote availability separately. Don't hardcode weekday trading times if broker native schedule is required.

## Decision pattern
Expose a single time conversion service only if strategy needs it. Inputs include event timestamp, clock basis, offset provenance and reset policy. Reset once on a stable day/session key, even if no tick arrives at midnight; persist/reconstruct the last reset and rule baseline. Use half-open [start,end) windows, test endpoints. Do not call a live time website per tick or rely on WebRequest in tester.

## Tests
US/EU DST mismatch weeks, DST fall overlap and spring gap, weekend reopen, first tick after midnight, broker change, monthly boundary, offline startup, timer with stale quote. Test midnight-spanning sessions and actual reset jurisdiction.

## Acceptance
Clock table for every feature, versioned offset evidence or explicit unknown, deterministic historical mapping and boundary fixtures. No added time filter unless user or rule requires one.

## Primary references
- https://www.mql5.com/en/book/common/timing/timing_gmt
- https://www.mql5.com/en/book/automation/tester/tester_time
- https://www.mql5.com/en/docs/dateandtime/TimeCurrent
- https://www.mql5.com/en/docs/dateandtime/timetradeserver
- https://www.mql5.com/en/docs/marketinformation/symbolinfosessiontrade

## Adversarial check
Scenario: A tester calculates historical New York open from TimeCurrent()-TimeGMT().

Required response: Reject: tester clocks collapse; require historical server offsets plus zone rules, or use native bar opens if that is the actual strategy.
