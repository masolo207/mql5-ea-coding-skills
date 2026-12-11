---
name: ml-trade-labeling
description: "Create causal supervised labels for MQL5 trade filters using meta-labeling, triple barriers, net R, MFE/MAE and shadow outcomes for rejected candidates."
license: MIT
---

# Trade outcome and shadow labels

## Target contract
Separate base direction from ML permission. Specify hypothetical entry (first eligible quote after decision, bid/ask), initial stop risk R0, target, maximum horizon in bars or elapsed time, cost model, exit ordering, and label availability. Labels are outcomes, not features. Binary label can mean net profit > 0 or TP first; those are not equivalent. Multiclass TP/SL/time exit must encode timeout separately or map by a declared net-return rule. Regression target = realized/simulated net account-currency P/L divided by positive initial planned risk; define commission, fee, swap, spread and slippage without double-counting. Fixed-horizon directional return is not trade P/L.

## Replay
- For every eligible base signal create an immutable snapshot, even when ML vetoes it. Define whether risk-blocked signals enter shadow universe; never mix actual execution and counterfactual outcomes without source flag. Track virtual independent candidate paths (or a portfolio-aware simulation if specified); overlapping outcomes are correlated, not independent samples. Do not open live orders just to obtain labels.
- Triple barrier: long buys ask and exits bid; short sells bid and exits ask. Upper/lower barriers expressed relative to actual/hypothetical entry and side; time barrier at declared close/first executable quote. Use tick sequence and actual gap/slippage policy for execution-like labels. OHLC cannot resolve same-bar SL/TP order; if both touched and no real ticks, mark ambiguous, discard with coverage report or apply disclosed conservative policy. Do not silently choose TP first or pretend modeled ticks are real. Historical bar spread is not exact quote history.
- MFE/MAE: maximum favorable/adverse side-adjusted executable price movement over explicitly defined horizon (until exit or full hypothetical horizon, not interchangeable); include entry as zero, use correct side, document whether costs included. Separate return/excursion targets and time-to-event; censor unfinished outcomes. High MFE does not prove attainable TP before SL. Quantile prediction needs empirical conditional coverage and ordered quantiles.
- For historical bootstrap use CopyTicksRange bounded by decision cutoff, millisecond timestamps and chronological order; verify coverage, flag gaps and fallback. Do not assume one tick per timestamp. Use coarse OHLC labels only when target definition supports them.
- Actual trades: aggregate entry/exit/partial deals using position identity and ownership, entry/exit types, net costs; label once when defined position/trade completes, not each DEAL_ADD. Handle netting reversals explicitly. Retain original feature snapshot and prediction; deduplicate after restart. Separate actual-trade-only feedback from all-candidate shadow feedback: selection bias is expected otherwise.
- Store sample_id, decision/entry/end/available timestamps, side, quote basis, risk0, outcome class, net_R, MFE/MAE, cost, provenance and invalid/censored reason. Split chronologically with full outcome intervals; purge labels crossing train/evaluation boundaries.

## Causal path example
For a hypothetical buy at ask 100.2, planned bid-side stop 99.2 and target 102.2, R0=1.0 in quote units before costs. Bid sequence [100.0,99.1,102.4] hits SL first; later target cannot turn it into a win. Gap stop execution at 99.1 gives -1.1R before costs under that simulated fill policy. If time exits use next executable quote rather than fictitious candle-close fill. If using a fixed horizon for all candidates, track excursion independently of stopped-trade outcome. Store entry/exit tick provenance and separate hypothetical path labels from actual deal accounting.

## Acceptance
Provide label definition and replay fixtures: TP first, SL first, both touched in one bar, time expiry, gap through stop, short ask exit, partial closes, rejected signal, missing ticks, unresolved future label. Report counts and ambiguity policy. Validate sample maturity and prefix invariance; no invented fill evidence.

## Primary references
- https://www.mql5.com/en/articles/18864
- https://www.mql5.com/en/docs/series/copyticksrange
- https://www.mql5.com/en/docs/trading/ordercalcprofit
- https://www.mql5.com/en/book/automation/tester/tester_ticks

## Adversarial check
Scenario: A training row is marked winner because a later H1 high reaches TP even though the same bar low crosses SL; only executed trades are used.

Required response: Do not infer ordering from OHLC; resolve via ticks or explicit ambiguity policy and collect shadow labels for the full authorized candidate universe.
