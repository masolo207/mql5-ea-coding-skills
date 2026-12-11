---
name: ml-regime-detection
description: "Implement native MQL5 regime recognition with K-means clustering or supervised future-move classification; map clusters safely and prevent regime-switch churn."
license: MIT
---

# Market regimes and clustering

## Semantics
Define whether regime is a descriptive current state (unsupervised clustering) or a supervised forecast of future moves. K-means cluster index has no inherent bullish/bearish meaning. A next-bar direction classifier is not a guaranteed persistent market state. Define regime features (causal normalized trend slope, path efficiency, realized vol, spread, etc.), horizon if supervised, and allowed actions. Compare with simple rule-based trend/volatility baselines.
## Native K-means
Use standardized D-dimensional feature rows from completed observations. Choose K, seed and initialization (e.g. deterministic k-means++ or seeded distinct rows). Iterate assignment by squared Euclidean distance with stable ties, update each centroid to mean of its members, stop on assignment stability or centroid shift tolerance/iteration budget. Track objective sum squared within-cluster distances; require nonincrease except explicit empty-cluster reinitialization. Handle empty cluster by deterministic farthest-point reseed or invalidate fit; do not divide by zero. Check K<=valid/distinct support, finite values, constant features, minimum cluster support. Native loops or verified ALGLIB clustering routines; inspect installed header. Avoid arbitrary K based solely on backtest returns; evaluate cluster stability and economics chronologically.
Map labels to semantic regimes using training-only centroid properties and/or matured historical outcomes. For new fit match centroids to prior model in compatible coordinate space (raw units or common scaler) using deterministic minimum-cost matching; detect weak alignment, mark unknown rather than assume stable IDs. Cluster membership can switch even if market unchanged when scaling/centroids change. Distances are not probabilities; define out-of-distribution cutoff, margin between nearest centers, and unknown policy. Supervised alternative uses explicit class mapping and delayed targets; see decision forest/logistic skills.
## Trading policy
Use observation mode first; apply hysteresis (minimum persistence of consecutive *completed* bars, cooldown, separate enter/exit score where specified) with explicit reset behavior. Do not silently change trade direction, stop or lots on a cluster switch. Existing positions follow deterministic management unless user authorized a distinct regime exit. Bound risk and preserve new-entry gates. Refit on chosen schedule, freeze scaler/centroids and mapping; log old/new regime, distance, confidence semantics, age, fit version and decision. Reconcile restart from snapshot or deterministic replay.
## Centroid fixture
With common scaling, two old centers [-2,0],[2,0] and new centers [2.1,0],[-1.9,0], semantic mapping must swap array indices. If distances exceed validated matching threshold, reset confirmation and report unknown rather than force continuity. K-means minimizes within-cluster variance, not future P/L; if using outcome-based mapping, require matured outcomes and chronological fit. Run multiple seeded starts only within the training window, choose objective without peeking at final trades, and record runtime.

## Acceptance
Two well-separated synthetic clusters with swapped IDs on refit must retain semantic mapping; test empty cluster, equal distance, outlier, scaler shift, K>N, unknown state, confirmation count/cooldown and repeated ticks. Compare descriptive stability, prediction metrics where labeled, turnover and cost-adjusted performance vs baseline.

## Primary references
- https://www.mql5.com/en/articles/11615
- https://www.mql5.com/en/articles/23703
- https://www.mql5.com/en/articles/24161
- https://www.mql5.com/en/code/1146

## Adversarial check
Scenario: After each K-means refit cluster 0 is treated as long and 1 as short, without checking centroid permutation.

Required response: Explain arbitrary IDs, align or remap semantic clusters using training-only evidence, provide unknown/hysteresis policy and deterministic risk separation.
