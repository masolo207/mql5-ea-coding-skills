---
name: ml-model-validation
description: "Validate adaptive trading ML chronologically with delayed labels, prequential scores, calibration, costs, selection control and baseline comparisons."
license: MIT
---

# Chronological model validation

## Protocol
Predeclare candidate universe, feature/label definitions, train/validation/final intervals, fit cadence, minimum coverage, metric and comparison baseline. Use chronological rolling/anchored folds; no shuffled split of financial windows. Purge training rows whose full outcome availability overlaps evaluation; add gap/embargo when information intervals or selection require. Fit scaler, feature selection, imputation, model and calibration only on authorized training/validation portions. A repeatedly inspected holdout is development. Record all tried variants, random seeds and failed fits. Compare candidate models on identical data/labels, quote/cost rules and risk constraints.
In a prequential simulation predict at t, log immutable probability/model version, resolve target after its availability and score the original prediction, then train per declared update policy. This is compatible with adaptive final holdout only if policy is frozen and uses past outcomes exactly as production would; no ex-post model or threshold selection. Compare to baseline no-ML EA, constant base-rate/mean prediction and simple deterministic filter where appropriate. Observation and disabled modes must leave trade decisions unchanged.
## Metrics
Binary: Brier mean((p-y)^2), log loss with numerical clipping explicitly disclosed, ROC-AUC/PR-AUC if both classes exist, precision/recall, class counts, reliability bins with counts, calibration intercept/slope where support allows. AUC is ranking, not calibration. Use chronological validation to fit calibration (e.g. logistic calibration or isotonic only with support); do not calibrate on final scores. Votes or arbitrary confidence not automatically probability. Regression: MAE/RMSE, bias, residual stability; quantiles use pinball loss and empirical coverage. Multiclass use correct label ordering and per-class support. Native matrix metric helpers are conveniences; verify argument orientation, enum and behavior on one-class data.
Trading: report total candidates, matured, missing, accepted/rejected/abstained, coverage, actual/shadow distinction, net R, returns, equity drawdown, risk, turnover, exposure and costs. Higher hit rate or PF with fewer trades not proof of improvement. Compare at same risk and paired time intervals; include no-position intervals and dependence (block bootstrap or other justified uncertainty). For binary fixed payouts EV=p*win-(1-p)*loss-cost; with timeout/variable payoff use conditional expected net return, not binary shortcut. Do not apply score as risk multiplier without authorization and validation.
## Evaluation fixtures
For predictions [0.8,0.3] and binary targets [1,0], Brier=0.065; a constant 0.5 baseline scores 0.25. For the same observations log loss=-(log(0.8)+log(0.7))/2. A prediction made at 10:00 whose label matures at 22:00 cannot be used to train a 12:00 model. Score by prediction time for fold attribution and by availability for online update. Distinguish model selection, calibration and threshold choice; record explicit train/validation boundaries. Use paired block-level analysis rather than treating overlapping setups as IID.

## Acceptance
Produce fold manifest, per-version prediction ledger, base rates, calibration/coverage and cost-adjusted results with uncertainty, untouched evaluation and limitations. Tests: train cutoff overlap, one-class ROC undefined, extreme probabilities, zero trades, rejected labels, shifted labels, seed repeat, identical baseline and future-data perturbation. Never claim observed improvement without actual tests.

## Primary references
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://escholarship.org/uc/item/4w1110bb
- https://www.mql5.com/en/articles/23700

## Adversarial check
Scenario: An EA chooses the best ML threshold on its final period, reports 90% accepted-trade accuracy and ignores rejected trades.

Required response: Treat final period as selection data; evaluate frozen chronological policy with coverage, calibration, all-candidate labels, costs and independent baseline.
