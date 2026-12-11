# Native adaptive ML workflows (v4)

Use only skills needed for the requested mechanism. These are engineering instructions, not a trading library or a promise of edge. No Python, ONNX, DLL or service is required for native EA fitting; optional development utilities are separate.

## Routing
| Objective | Load |
|---|---|
| New native ML EA | native-ml-mql5, ml-rolling-window-training, ml-feature-engineering, ml-trade-labeling |
| Historical similarity | ml-knn-pattern-matching |
| Binary filter | ml-logistic-regression |
| Continuous return/excursion | ml-ridge-regression |
| Nonlinear supervised model | ml-decision-forest OR ml-neural-network-training, if justified |
| Market regime | ml-regime-detection; supervised learner only if needed |
| Drift or persisted learning | ml-model-drift-retraining |
| Every ML evaluation | ml-model-validation, ml-strategy-tester-integration, lookahead-bias-prevention, ea-unit-testing |

Use existing trade, risk, event, broker and backtest skills for the actual EA. Do not load all 13 learners/workflows merely because ML was mentioned. ONNX inference is a separate integration path.

## Model contract (fill before implementation)
- Candidate identity and universe; signal timestamp, earliest execution quote and feature availability.
- Ordered feature schema, causal lookbacks and warm-up, side and units, train-fitted transform.
- Label target, quote/exit/cost model, horizon, label availability and missing/ambiguous policy.
- Window unit and length, strict vs warm-start/online semantics, retrain cadence, seed, model age and minimum support.
- Prediction meaning, gate, disabled/observe/filter semantics, invalid-state behavior and risk authority.
- State isolation, recovery, timing budget, validation folds, baseline and actual evidence.

## Worked timeline
At first executable tick of H1 bar 0, shift 1 is the just-completed signal bar. For a 12 completed subsequent bar horizon, shift 13 can have a fully matured label using shifts 12..1, subject to execution and availability rules. No feature or training label uses bar 0's future OHLC. Fit on retained matured rows, record cutoff, then predict shift 1. This is a timing example, not a mandate to use H1, 12 bars, or any particular strategy.

A last-1000-bar window with 2% candidate frequency provides at most about 20 candidate rows before warm-up, maturity, quality and overlap exclusions. Inadequate support should be visible, not compensated by invented outcomes or unapproved window expansion.

## Evidence contract
Record stable prediction and label IDs, fit/model version, cutoff, source provenance, actual/shadow outcome, feature schema, sample counts and reason codes. Test deterministic math fixtures, chronological prefix invariance, disabled/observe parity, restart and independent optimization agents. Use actual MetaEditor build/log/EX5 and Strategy Tester report when available. Otherwise mark native evidence NOT RUN; host tests do not certify MQL5. See evals/cases.json for adversarial prompts and docs/native-ml-source-review.md for research limits.

## Example request
"Add an optional native KNN filter to my existing H1 EA. Use a strict last-N completed-bar window, shadow labels for all base setups, no external dependencies, and preserve disabled-mode trades. Report causal cutoff and real compile/test evidence."
