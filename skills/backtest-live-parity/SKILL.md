---
name: backtest-live-parity
description: "Use when an EA differs between live/demo and Strategy Tester, comparing trades across environments, migrating data dependencies or debugging missed and extra trades."
license: MIT
---

# First-divergence diagnosis

## Freeze comparable inputs
Record source/EX5 hash, terminal build, .set, account mode, symbol spec, feed, bar/clock basis, spread, fees, swaps, execution delay, tester tick mode and history coverage. Real ticks are closest available history but do not reproduce live liquidity/latency; missing tick history may be modeled. Avoid claiming perfect parity when fills cannot be matched. Use same feed/session and warmup before investigating broker differences.

## Trace schema
Use a stable logical key: module, symbol, timeframe, bar or tick identity, level/state, decision sequence. For each signal log decision time and quote/feature availability, bid/ask, inputs, predicate results, desired side, gate result/reason, intent ID; log request/check/result retcodes and actual order/deal/position IDs, fill price/volume/time, costs and exit reason. Log both denied and accepted decisions. Keep trace instrumentation optional and bounded; no secrets.

## Diagnose first divergence
1. align timestamps with confirmed timezone and precision; compare data readiness and feature values before trade actions.
2. compare strategy transitions and signal decisions.
3. compare permissions, risk and position gates, order request normalization and results.
4. compare actual fills, partials, rejected orders, latency, stops, swaps, commissions and subsequent state. Don't line up trades by ordinal if earlier trade missing.
5. classify divergence as market data, scheduling, strategy, execution, accounting or unknown; prove root cause with controlled replay before patching.

## Tester-specific traps
WebRequest and live economic calendar are unavailable in tester. Inject timestamped historical snapshots if needed, not synthetic success or silently disabled filters. File sandboxes differ across agents; timer frequency and clock semantics differ. No network dependence for deterministic tests; use explicit simulation mode with equivalent inputs, never a secret shortcut. Compare traces with stable keys; repository scripts/compare_traces.py is an optional strict CSV utility, not a runtime dependency.

## Acceptance
Earliest mismatch evidence, relevant snapshots, one targeted change and regression. State what cannot be replicated (liquidity, execution, missing data). Do not use profitability alone as parity evidence.

## Primary references
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/book/advanced/calendar
- https://www.mql5.com/en/book/automation/tester/tester_time
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction

## Adversarial check
Scenario: Tester shows fewer losses because news filter is silently disabled when Calendar API fails.

Required response: Reject silent bypass; replay point-in-time news data or label test incomparable, log decision gates and locate first mismatch.
