---
name: ml-model-drift-retraining
description: "Monitor native MQL5 model drift and design bounded retraining, fallback and restart behavior with delayed trade labels."
license: MIT
---

# Drift, lifecycle and recovery

## Drift contract
Distinguish covariate drift P(X), label/base-rate drift P(Y), conditional concept drift P(Y|X), and execution/data-quality changes. A loss streak or feature shift alone does not establish concept drift. Monitor causal rolling feature summaries and out-of-range/missing rates; separately monitor prequential Brier/log loss, residuals, calibration, coverage and realized utility on matured labels with original predictions. Do not monitor training fit error as future performance. Record sample counts, maturity delay and model versions. Sparse and overlapping financial outcomes make detector false alarms likely.
Use fixed scheduled retraining as baseline; optionally add drift triggers (e.g. predeclared rolling loss change, Page-Hinkley/CUSUM, ADWIN only if correctly implemented and assumptions documented). Define reference window, threshold, minimum support, cooldown, max fit rate, warm-up and stale age; tune detector only on development history. Do not claim distribution-free guarantees for dependent market data. Feature-only alarms can trigger investigation or conservative block, not prove outcome degradation. Missing data/invalid features have separate handling.
## Safe adaptation
State machine UNREADY -> FITTING -> VALIDATING -> READY; on failure DEGRADED/STALE with explicit entry policy. Existing active model remains immutable until candidate fully validated; old snapshot only if within age/compatibility policy. Avoid frequent flip-flops; drift warning may schedule fit, not automatically increase exposure. Existing positions and risk-reducing operations remain independently managed. Retraining must use matured rows and fit-only transforms; strict window rebuilds from scratch. No retroactive orders after catch-up.
Persist schema, symbol/timeframe, strategy/config hash, model version, trained-through decision/label cutoff, scaler, parameters, pending label queue, last processed sample ID, RNG/optimizer state if online and detector state. Validate version, lengths, checksum and time on load; never use future-trained or foreign instance files. Use versioned snapshots and commit marker/recover last intact record; verify MQL5 file/DB API semantics, flush and handle torn writes, do not assume rename is atomic. Prefer deterministic rebuild for simple batch learners. Isolation includes tester pass and account/symbol/magic/instance; do not share live state with test agents. No claim of crash-safe recovery without fault tests.
## Simple detector baseline
For a defined rolling matured-loss stream, compare recent and reference mean Brier or residual loss only after minimum support; require sustained threshold exceedance, cooldown and max retrains per period. Log both means/counts and trigger reason. Treat this as a heuristic, not a p-value. Use no-drift and drift fixtures with label delay; compare scheduled-only vs trigger-based policy, not just best outcome. Include Gama et al. (2014), DOI 10.1145/2523813, for adaptation/prequential evaluation terminology; the open survey landing page may be access-limited.

## Acceptance
Test synthetic abrupt/gradual/no drift, label delays, sparse support, false alarm/cooldown, corrupted/foreign/future state, restart mid-fit and duplicate update, failed challenger, model expiry and no new risk when invalid. Measure detection delay/false alarms, fitting time, coverage and actual utility with same policy; record not-run checks.

## Primary references
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11220237/
- https://doi.org/10.1145/2523813
- https://www.mql5.com/en/articles/23700
- https://www.mql5.com/en/articles/24161
- https://www.mql5.com/en/docs/runtime/testing

## Adversarial check
Scenario: A model retrains after two losses and increases lots; it loads a saved snapshot trained after the tester start date.

Required response: Reject unvalidated drift inference and risk escalation; require causal versioned state, delayed metrics, bounded retraining and safe fallback.
