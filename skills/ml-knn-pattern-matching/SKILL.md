---
name: ml-knn-pattern-matching
description: "Implement native MQL5 k-nearest-neighbor classification/regression or historical candlestick analog search with rolling examples and uncertainty gates."
license: MIT
---

# KNN and historical analogs

## Model
KNN is lazy supervised learning, not an untrained magic predictor. Store matured feature/target rows; fit scaling on eligible rows. Select k and metric using chronological validation, not current query outcome. For standardized feature vectors x and q use squared distance sum_j a_j*(x_j-q_j)^2, a_j>=0; no sqrt needed for ranking. Use Euclidean or justified alternative; scaling and redundant dimensions affect distance. Do not use raw gold price or timestamps as arbitrary distance units. For multi-bar sequences encode causal normalized shape with fixed alignment; dynamic time warping only if explicitly justified and bounded.
Use stable sample ID tie-break, valid k<=N; avoid silently reducing k without policy. For weighted neighbors w=1/(d+epsilon) or bounded kernel, define whether d is squared or actual distance; exact matches require explicit policy (e.g. average all exact matches, report ties). Normalize weights, verify finite positive sum. Classification score=sum(w*y)/sum(w) for binary labels; multiclass votes by class. Regression = weighted mean; empirical weighted quantiles for MFE/MAE/net R with clear definition. Raw vote fraction is not calibrated probability.
Reject if too few eligible rows, insufficient unique support, excessive nearest/kth distance, degenerate features or no class support as required. Track neighbor IDs, distances, time span, effective weight count (sum w)^2/sum(w^2), overlap and class counts. Effective weight count does not correct time dependence. Compare against unconditional base rate/mean return. Use smoothing only if explicitly specified.

## MQL5 implementation
- Native arrays or matrix rows; bounded linear scan O(ND) plus top-k list/heap or stable sort. For a few thousand rows prefer simple exact scan; only use KD-tree/ALGLIB nearest-neighbor routines after verifying installed signatures, correctness and measured need.
- On each eligible new bar evict rows outside defined window, resolve newly matured labels, freeze scaler with dataset version. Query current feature vector against only available rows, never itself or overlapping future label. If strict last-N, recompute scaler on retained samples as required. Do not compare distances across differently scaled rows.
- For small N and D limit features, consider side-aligned pooling and time-distance constraints if validated. Do not count duplicate/overlapping candles as independent evidence; evaluate blocked periods and neighbor reuse. A low neighbor distance does not guarantee success.
- Keep output observational or gate authorized entries only. No retrospective execution; log score, support and reason. Cache rows, do not rescan all history every tick.

## Efficient deterministic reference algorithm
Pseudocode: validate query and fit version; scan retained sample rows; compute finite weighted distance; insert (distance, stable ID, target) into bounded sorted top-k buffer; apply distance/support gates; compute normalized vote/mean and diagnostics. If using all exact matches, scan separately or retain all distance-zero IDs even beyond k; explicitly report effective sample count and conflict. Prefer deterministic scan over approximate nearest-neighbor search until measured. Complexity O(ND+Nk) with bounded insertion list, O(ND+N log k) with heap. Test against full sort on same fixture and tie order. CandleCode's ZigZag-based database is not directly causal at pivot time; only use confirmed information or independent causal candidate detection.

## Acceptance
Fixture x=[0,1,3], y=[0,1,1], query=1.2, k=2, uniform unscaled Euclidean gives IDs for 1 and 0, vote 0.5. Test exact duplicates/conflicting labels, ties, k>N, expired row, constant feature, distance rejection, finite values, long/short symmetry and brute-force equivalence. Report chronological baseline, coverage, cost-adjusted utility and actual native test status.

## Primary references
- https://www.mql5.com/en/articles/11678
- https://www.mql5.com/en/articles/21319
- https://www.mql5.com/en/code/1146
- https://www.mql5.com/en/articles/21514

## Adversarial check
Scenario: KNN queries 20 nearest examples from 18 matured rows, normalizes with the full history and treats 80% votes as calibrated win probability.

Required response: Reject insufficient support or use explicit k policy; train-only scaling, maturity and distance gates; distinguish votes from calibrated probabilities.
