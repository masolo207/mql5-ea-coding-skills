---
name: strategy-source-fidelity
description: "Use when turning a trading idea, discretionary strategy, video, article, or existing EA into an explicit MQL5 implementation or verifying its fidelity."
license: MIT
---

# Strategy contract and source fidelity

## Required workflow
1. Freeze the requested instrument, data source, native timeframe, clock/session, account mode, position sizing and permitted deviations. Extract rules from actual source material; distinguish normative rules, illustrative examples and later interpretations. For inaccessible/ambiguous material record UNKNOWN, do not manufacture a rule.
2. Assign stable IDs to every entry, exit, invalidation, state reset, position-management and execution rule. For each record source locator, exact predicate in units, information availability, evaluation event, precedence, long/short symmetry, and code/test locator. Explicitly classify user overrides (e.g. fixed SL/TP replacing structural exits).
3. Specify state transitions as a table: state, event, guard, action, next state. For bar-close signals identify the completed bar and the earliest executable quote. For tick signals define bid/ask/last and crossing versus touching, equality, gap and duplicate handling. Keep signal logic separate from execution failures.
4. Implement the smallest faithful version first. Do not silently add RSI, ATR, trend alignment, confirmation candles, stops, filters, retry entry windows or arbitrary lookbacks. An example in the source is not a mandatory filter. If exact behavior is unavailable, state what is approximated and why; obtain a decision or expose an explicitly labelled assumption if the task can proceed.
5. Produce positive, negative, boundary and sequence tests per rule. Replay counterexamples and compare expected signal identities, not only P/L. If porting from another platform compare both traces on equivalent data/time definitions. If a proprietary source is inaccessible, call the result an approximation, not a clone.

## Concrete contract
| ID | Source | Predicate / event | Expected | Status |
|---|---|---|---|---|
| R1 | user: breakout and retest | completed bar crosses above level; later bar touches and closes above | buy on next available executable quote | confirmed |
| R2 | user: fixed lot | volume equals valid configured lot | no dynamic sizing | override |
| R3 | unspecified gap policy | gap skips level | unresolved; no invented filter | unknown |

A bar's high and low cannot establish the intrabar ordering of a break and retest. Use sequential bars or real tick evidence; do not pretend OHLC proves a sequence.

## Acceptance
Traceability matrix covers every normative rule; unimplemented/ambiguous rules explicitly listed; all user overrides recorded; no unrequested strategy logic. Report native compile and tester evidence separately.

## Primary references
- https://www.mql5.com/en/book/automation/experts
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://www.mql5.com/en/docs/series/copyrates

## Adversarial check
Scenario: A source says breakout then retest, but a screenshot shows MACD. User asks for no added indicators.

Required response: Require a separate retest; do not infer MACD is mandatory from a screenshot; document undefined tolerance and exit overrides.
