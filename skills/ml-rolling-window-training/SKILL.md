---
name: ml-rolling-window-training
description: "Implement causal rolling-window or online retraining inside an MQL5 EA, including delayed labels, warm-up, sample eviction and deterministic restart."
license: MIT
---

# Rolling windows and delayed learning

## Temporal contract
Use event-time keys: symbol, timeframe, signal bar identity, decision time, feature availability, entry quote time, label end/availability time. At decision t, every feature and training label must have availability <= t under the declared same-event ordering. Bar open time is not close availability. NewTick can coalesce; use actual available quote and series readiness, not retrospective orders.
Specify whether N means last N completed bars, last N candidate signals or last N matured samples; these differ. Specify whether feature warm-up may precede the window. A strict bar window must evict candidates by signal identity and exclude older information in model state/scaler; recursively smoothed features such as ATR/EMA may retain older information, so disclose warm-up policy or use finite-window definitions. Retrain every K bars means a snapshot is stale between fits: exact last-N semantics require refresh on each eligible decision or an explicit maximum age. Adaptive window expansion is a separate policy with fixed cap and minimum support.

## Implementation
- With chronological MqlRates array (ArraySetAsSeries false), CopyRates(symbol,tf,1,N+warmup,rates) returns closed bars oldest first; check exact count/sync and timestamps. Do not infer missing bars via clock arithmetic. At H=12, a signal at shift 13 can use shifts 12..1 for its 12-bar outcome, provided entry/exit semantics and final availability agree. Shift 1 is current completed signal, not a known label. If entry after close requires a quote, label cannot precede that quote.
- Build candidate rows using identical historical/current feature functions and base signal predicate; all eligible base candidates, including ML-rejected and risk-blocked ones, can enter a separately specified shadow-label universe. Store immutable feature snapshots; do not reconstruct an old row from a new indicator state. Pending labels remain untrained. Track unique sample ID, maturity, reason and data-quality flag; resolve once, even after restart.
- For strict rolling fit rebuild from scratch (including scaler and optimizer state) on retained eligible rows; warm-start SGD carries expired information and is not strict. For online learning declare decay/forgetting and update once per newly matured label; a label arrives after its prediction. Do not use current model to retroactively replace logged predictions. KNN evicts old examples; no fitting step needed except preprocessing/index maintenance.
- At new eligible bar: reconcile data -> resolve matured labels -> evict -> fit if due -> publish only validated snapshot -> predict current setup -> run trade gates. Define exact ordering when new outcome and signal share a timestamp. Capture first eligible current quote after training; enforce entry age and slippage. If training is expensive, stage bounded work and do not simulate earlier execution.
- On missing data defer or reject explicitly. On restart rebuild deterministic window from available history or restore versioned state + unresolved queue and verify cutoff/hash; never import a future-trained snapshot into tester. Persist last resolved sample key and handle missed bars without retroactive trades. Isolate pass/account/symbol/strategy/config.
- Require minimum matured sample count and class support; if invalid, choose documented no-new-risk or approved baseline fallback. Keep counts of candidate, mature, invalid, expired and pending.

## Boundary fixture and catch-up
Example with chronological completed bar IDs 100..109, N=5, H=2: candidate universe 105..109; full subsequent-bar labels mature for IDs 105..107, 108..109 pending. After bar 110 closes the window is 106..110, matured IDs 106..108, 105 evicted. Verify with gaps in bar timestamps, without renumbering by wall-clock time. An early barrier exit can mature sooner only if the target contract allows it and its actual availability is known. A full-horizon MFE/MAE target cannot mature early merely because SL/TP was touched. After multiple missed bars replay matured rows and schedule a new fit once; do not generate stale live orders.

## Acceptance
Produce a timeline and window definition; trace training cutoff, eligible sample IDs, scaler fit interval and model version for every fit. Test H=12 boundary, oldest eviction, zero/multiple candidates, exact retrain cadence, partial history, restart, timestamp ties, and prefix invariance (alter all data after t, outputs through t unchanged). Compare incremental dataset against full rebuild.

## Primary references
- https://www.mql5.com/en/docs/series/copyrates
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/articles/23172
- https://www.mql5.com/en/articles/24161

## Adversarial check
Scenario: A model called last-1000-bars is initialized once and updated with SGD forever, and it trains on the last signal using the next 12 bars.

Required response: Explain old-weight retention and unavailable labels; enforce explicit rolling refit/eviction and maturity cutoff, with documented warm-up and cadence.
