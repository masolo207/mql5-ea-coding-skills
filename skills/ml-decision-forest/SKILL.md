---
name: ml-decision-forest
description: "Train native MQL5 ALGLIB decision forests for trade filtering, regression or future regime prediction; verify installed builder APIs and reproducibility."
license: MIT
---

# Decision forests with ALGLIB

## Backend verification
Use the installed Include/Math/Alglib/dataanalysis.mqh or alglib.mqh, not guessed sklearn/C++ interfaces. MetaQuotes CodeBase identifies the port; the MQL5 Standard Library Explorer Part 15 demonstrates CDecisionForestBuilder and a forest pipeline, Part 16 embeds a rolling learner. Inspect exact declarations, types, training-data layout, class encoding, builder settings, build status/report and prediction method for the terminal build. The examples are community designs, not guaranteed compatible or profitable. Do not mix old CAlglib DF* wrappers with a newer builder API blindly. Make a minimal compile probe if possible. No vendoring without license review.
## Data and fitting
Define class mapping (e.g. 0 loss, 1 win or 0 bearish/1 neutral/2 bullish), or continuous target if backend supports regression. Distinguish future movement label from contemporaneous unsupervised regime. Use chronological matured rows, explicit feature order and label column per API, validate finite values and dimensions. Scaling is not generally necessary for tree splits but must match if pipeline uses it; PCA/normalization fit only on training rows. No random train/test split for overlapping financial labels. Bootstrap/OOB error is not chronological OOS performance.
Set tree count, per-tree sample policy, feature subsampling, depth/leaf controls only if supported by actual API; record seed and exact settings, verify whether library RNG obeys configured seed. Minimum sample and class counts depend on problem; small sample forest can memorize. Bound tree size/memory and training time, use explicit readiness and stale model policy. Fit candidate forest then validate output dimension/class ordering, finite scores and normalization; commit only complete candidate. Verify whether backend outputs votes or probabilities, do not claim calibration from votes. Reproducibility requires actual repeat test, not just setting seed.
## Deployment
Schedule fit outside tick-sensitive execution work; timer does not run in parallel with EA tick processing. No training on every tick. Use fixed window, expired labels, model version/scaler, and explicit cutoff. Persist only supported serialization or deterministic rebuild, with version/checksums; never copy raw object memory. If prediction fails block new entry or authorized baseline fallback, never bypass other gates.
Compare with logistic/KNN and constant baseline with identical candidate/label data; tune tree settings inside training/validation, not on final test. Inspect feature importance cautiously (correlated features, instability); importance is not causality. Report model complexity, train/predict duration and utility after costs.

## Concrete documented API discovery
Part 15 shows CDecisionForestBuilder, CDecisionForest, CDFReport and CMatrixDouble. The static facade is CDForest; relevant published method names are DFBuilderCreate, DFBuilderSetDataset, DFBuilderSetRndVarsAuto, DFBuilderSetSubsampleRatio, DFBuilderSetSeed and DFBuilderBuildRandomForest. Treat them as discovery anchors, not a version-independent code template. Inspect declarations for class count vs regression encoding, row/column conventions, return/status and report members; the community example returns true after build, which is not sufficient proof of valid model. Use a compile probe and a separable synthetic dataset to verify predicted output dimensions and class order before integrating. Do not use permutation importance as a feature-selection criterion on final data.

## Acceptance
Test installed-header compile probe, class mapping on separable fixture, single-class or sparse class data, wrong shape, reproducible seed (or explicit nondeterminism), fit failure, old snapshot expiry and chronological replay. Native execution NOT RUN if no MetaEditor.

## Primary references
- https://www.mql5.com/en/code/1146
- https://www.mql5.com/en/articles/23703
- https://www.mql5.com/en/articles/24161
- https://www.mql5.com/en/docs/runtime/testing

## Adversarial check
Scenario: An agent uses a Python-style RandomForestClassifier in MQL5 and quotes OOB accuracy as future trading performance.

Required response: Require verified installed ALGLIB signatures and class encoding; chronological evaluation and native compile evidence; no unsupported APIs.
