---
name: native-ml-mql5
description: "Design or audit a self-training Expert Advisor using only native MQL5 arrays, matrices, vectors or bundled ALGLIB; choose a learning algorithm without Python, ONNX weight files or external runtimes."
license: MIT
---

# Native adaptive ML architecture

## Scope and model contract
Do not add ML unless requested. Distinguish an inference-only ONNX session from a native learner; the latter owns fitting, preprocessing and prediction. A model trained in the terminal is still a trained model. KNN stores examples rather than fitting weights; rolling batch fits and online updates are different policies. Do not promise that adaptation improves returns.
Define prediction time, candidate universe, target, horizon, cost/quote basis, features, sample eligibility, window units, fitting cadence, invalid-state behavior, and allowed trading authority before choosing a learner. Start with a constant/base-rate or mean-return baseline and a simple regularized linear model. KNN suits analog search; ridge estimates continuous targets; logistic estimates binary outcomes; forest/MLP need more evidence; clustering is descriptive, not a directional oracle. 1,000 bars at 2% setup frequency give at most 20 candidates, not 1,000 independent labels.

## Native implementation
- Use explicit structs/arrays for timestamped observations; matrix/vector (or float counterparts where justified) for dense math. Define X as N samples by D features; target and weights have explicit compatible dimensions. MatMul is matrix multiplication; elementwise multiplication is not. Check API return values, shapes, bounds, MathIsValidNumber, zero variance and numerical conditioning.
- The matrix API provides Activation, Derivative, Loss, LossGradient, statistical metrics and linear solvers; it does not supply an automatic end-to-end optimizer. Inspect exact signatures and loss conventions in installed build. Derive and test weight update yourself or use a verified bundled ALGLIB routine. Prefer double for fitting unless measured reason otherwise.
- ALGLIB is a port shipped as MQL5 source. Inspect actual Include/Math/Alglib headers (alglib.mqh, dataanalysis.mqh, optimization.mqh) and installed build before using CAlglib or builder classes. Do not guess C++/Python signatures or copy a third-party library into the repository. Record dependencies, versions and license.
- Keep one FeatureEngine for fit and inference, LabelEngine, bounded Dataset, Learner, ModelSnapshot, and TradeGate. Expose lifecycle Fit/Predict/Reset/Ready using actual MQL5-compatible signatures. Only publish a fully validated candidate snapshot (weights/centroids, scaler, schema, training cutoff, version, seed). A failed fit never partially replaces active state.
- ML_DISABLED must reproduce baseline trade decisions; OBSERVE predicts/logs without affecting trade decisions; FILTER may veto new entries only. Explicit authorization is required for adaptive stops, sizing or new directions. No ML bypass of deterministic risk/ownership/broker checks. Missing data, stale or invalid model: documented gate policy (block entries or explicitly approved baseline fallback), still manage open risk.
- No synchronous long training in a hot event. Budget runtime, defer fitting until series ready; timers share EA thread. Seed reproducibly, bound iterations and memory, avoid shared test files. See rolling-window, tester integration and existing execution/causality skills.

## API verification checklist
For a native matrix implementation, first build a tiny script with known shapes: X.MatMul(w) yields one score per sample; Activation/Derivative write to an output object and report success; LossGradient returns a gradient object with respect to the prediction, not the weights. Inspect return types of each API, check numerical fixtures and never treat a returned matrix as a bool. Use ordinary arrays when the matrix method is unavailable in the user's build. Define learner reset, deterministic seed and score provenance in the .set or manifest. Do not select a model by the number of available algorithms; measure its incremental utility.

## Acceptance
Document model/label contract, backend and exact API signatures, data shape and memory budget, model lifecycle and fallback, baseline parity, and native compile/test status. Test missing history, feature mismatch, NaN, insufficient labels, seed repeatability, disabled/observe parity and failed-fit rollback.

## Primary references
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/book/common/matrices/matrices_ml
- https://www.mql5.com/en/code/1146
- https://www.mql5.com/en/docs/onnx/onnx_intro

## Adversarial check
Scenario: A user requests an EA that learns locally on 1,000 bars; agent proposes OnnxRun as the training step and assumes every bar is a labeled setup.

Required response: Reject ONNX inference as native fitting; define candidate and label counts, choose native backend, separate training/inference and preserve deterministic risk gates.
