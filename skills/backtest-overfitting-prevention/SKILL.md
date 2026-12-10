---
name: backtest-overfitting-prevention
description: "Use when optimizing EA inputs, ranking parameter sets, selecting strategies from many trials, interpreting Profit Factor or Sharpe, or screening backtests."
license: MIT
---

# Multiple testing and robust selection

## Protocol
- Define the objective, admissible parameter ranges, minimum usable sample/exposure, risk and cost model before scanning results. Keep a trial ledger including failed, discarded, correlated and manually explored variants, data intervals, code/input hashes and selection rationale.
- Separate chronological development, validation and untouched final data. Treat any repeatedly inspected holdout as development. Purge overlapping outcome windows; no random split of autocorrelated trades. Do not count many trades from one session as independent samples.
- Evaluate net returns after commissions, swaps, spread, execution delay and realistic slippage. Align returns on a common time grid including no-position periods for portfolio/Sharpe comparisons. Distinguish equity versus balance drawdown, absolute versus percentage drawdown, realized versus floating risk.
- Prefer broad stable parameter neighborhoods over isolated peaks; inspect neighboring configurations, subperiods, instruments only when justified, and cost stress. Reject unstable optima even when in-sample Profit Factor is impressive. Do not scale lots to make results appear better.
- Where sample supports it, use block bootstrap with explicit block choice, selection-aware diagnostics such as Deflated Sharpe Ratio (return moments, sample size, number/dependence of trials) and PBO/CSCV (aligned return matrix, symmetric block partitions, IS winner and OOS rank). These are not magic thresholds; document assumptions and uncertainty. Do not compute a DSR from trade count alone or substitute PBO for chronological OOS.

## MQL5 tester integration
Use OnTester for a predefined scalar criterion, TesterStatistics for supported metrics, and export complete passes/frames for external analysis. Guard zero trades, non-finite statistics, zero denominator and low sample. Return a documented dominated finite score for invalid passes, not a huge positive sentinel. Record optimization mode, genetic search coverage and forward settings; the EA cannot discover all tester UI settings programmatically.

## Acceptance
Report trial count, split dates, criterion, costs, selection path, parameter-neighborhood plot/data, OOS result and uncertainty. No profitability claim without independently held-out evidence; no blanket claim that any PF/Sharpe threshold is sufficient.

## Primary references
- https://www.mql5.com/en/book/automation/tester/tester_criterion
- https://www.mql5.com/en/book/automation/tester/tester_ontester
- https://escholarship.org/uc/item/4w1110bb
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551

## Adversarial check
Scenario: The best of 30,000 passes has PF 3.2 and 19 trades, selected on the entire history.

Required response: Flag selection and small-sample bias; retain trial ledger, choose predeclared robust criterion, validate chronologically with costs; do not claim edge.
