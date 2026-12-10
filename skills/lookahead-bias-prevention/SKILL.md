---
name: lookahead-bias-prevention
description: "Use when reviewing MQL5 time-series indexing, multi-timeframe signals, indicators, news, Python features, or suspected future-data leakage in backtests."
license: MIT
---

# Causal data and temporal alignment

## Invariants
Every input has an observation timestamp and an availability timestamp. At decision t, require availability <= t. Do not confuse bar open time with the time its high/low/close became known. Shift 0 is mutable except genuinely available fields (e.g. an already observed opening price); shift 1 is normally last closed relative to current series, not necessarily closed relative to an arbitrary historical event. No future-derived thresholds, labels or normalization statistics in trading inputs.

## Implementation
- Specify array orientation once. CopyRates/CopyBuffer put the oldest requested item at the start of physical memory; logical indexing depends on AS_SERIES. Check exact copied count, SERIES_SYNCHRONIZED and BarsCalculated where applicable, INVALID_HANDLE, EMPTY_VALUE and finite numbers. Never trade using stale output after a failed copy.
- For a current closed-bar decision, fetch shift 1 explicitly (e.g. one-element buffer and require CopyBuffer(handle,buffer,1,1,out)==1). For a historical lower-timeframe decision, locate the higher-timeframe bar at t with iBarShift; use the previous completed bar unless the requested field was already available. Verify returned timestamp and actual interval, including gaps; don't blindly subtract a fixed PeriodSeconds for MN1/session calendars.
- Use completed-bar data or timestamped live snapshots. Treat custom/repainting indicators as untrusted until their historical outputs are compared with recorded online outputs. A chart after the fact is not evidence of availability.
- For news use scheduled information known then and point-in-time release vintages; never revised actuals or retrospectively changed calendars as if known then. For ML fit scaler, features and hyperparameters using only training data.
- Split overlapping labels at boundaries using their full information interval. Exclude training samples whose outcome windows overlap evaluation; use a time gap when the feature/label design requires it.

## Tests
Prefix invariance: replay prefix ending at t, append or alter all later observations, assert signals through t unchanged. Boundary fixtures: first available tick of new H4 bar, missing HTF bar, exact timestamp equality, partial copy, zero/invalid handle and DST weekend. Compare trace keys and values, not just profits.

## Acceptance
List every series/buffer/feature, shift and availability proof; no silent stale-data fallback; no post-decision fills; prefix test result and source of data.

## Primary references
- https://www.mql5.com/en/docs/series/copyrates
- https://www.mql5.com/en/docs/series/copybuffer
- https://www.mql5.com/en/docs/series/ibarshift
- https://www.mql5.com/en/docs/series/barscalculated

## Adversarial check
Scenario: An M5 historical signal at 10:15 reads the final close of the H1 bar beginning at 10:00.

Required response: Reject the H1 close as unavailable at 10:15; use the last closed H1 bar or a genuinely recorded live snapshot and test prefix invariance.
