---
name: walk-forward-validation
description: "Use when planning or running rolling/anchored walk-forward testing of MQL5 strategies, validating new parameters, or evaluating a change over time."
license: MIT
---

# Chronological validation and deployment simulation

## Design before execution
Define training and following OOS window lengths from trade frequency/regimes, roll step, anchored vs rolling mode, optimization range, selection objective, minimum sample, transaction costs and reoptimization cadence. Reserve a final untouched holdout when possible. All timestamps, code/input hashes, data source, warmup and tester config recorded. Do not choose the best window size using final OOS.

## Per fold
1. Fit/optimize only inside training interval; keep all trials. Warm up on preceding history but exclude warmup trades/results. Exclude training labels/trades crossing into OOS or adopt an explicit boundary policy that does not read their future outcomes.
2. Select using a deterministic predeclared robust rule; lock .set or parameter hash before opening OOS. MT5 built-in forward splits one optimization period; repeated walk-forward requires distinct runs/windows and manifests. Record actual mode and data quality; final intrabar-sensitive validation uses real ticks where available.
3. Test locked parameters on immediate next OOS period. Define whether positions are carried across reoptimization or closed/reopened (and costs); don't magically reset equity or cherry-pick trades. Use actual deployment constraints. If using separate tester runs, explain limitations on continuous position state.
4. Stitch only nonoverlapping OOS return increments with correct chronological capital compounding or fixed-notional rule. Do not concatenate overlapping folds as independent profits. Report per-fold results plus combined equity/drawdown and coverage; use same return frequency and initial capital conventions.
5. Stress transaction costs, parameter perturbation, and broker feeds independently. Compare to unchanged baseline using paired same-window comparisons. No tuning on final test; if changed, reclassify it as development.

## Acceptance
Manifest with each train/OOS start/end, selected parameters, trial count, leakage boundary policy, costs and OOS metrics; show negative folds and uncertainty. Label skipped folds and missing data; no extrapolated guarantee.

## Primary references
- https://www.mql5.com/en/book/automation/tester
- https://www.metatrader5.com/en/terminal/help/algotrading/strategy_optimization
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://escholarship.org/uc/item/4w1110bb

## Adversarial check
Scenario: An analyst chooses parameters using both training and forward results then reports forward results as untouched.

Required response: Classify the forward period as selection data; lock parameters and evaluate on a later untouched interval.
