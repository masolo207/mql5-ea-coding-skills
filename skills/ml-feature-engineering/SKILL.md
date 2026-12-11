---
name: ml-feature-engineering
description: "Design causal financial time-series and candlestick features for native MQL5 model fitting, normalization and inference; prevent schema drift and leakage."
license: MIT
---

# Point-in-time features and preprocessing

## Feature specification
Define one ordered schema with name, dimension, unit, source symbol/timeframe, lookback, availability, direction convention, missing policy and finite range. Use identical production function for historical replay and current decision. A chart screenshot is illustrative, not numeric training evidence. Use only completed bars for a close-based strategy. Higher timeframe values must have been available at the candidate time, not merely shift 1 relative to now. Tick/spread/news features need actual point-in-time observations; do not use today's spread for historical signals.
For an impulse followed by a small-body two-wick candle, example candidate features (not mandatory rules):
- range = high-low; body=abs(close-open); upper=high-max(open,close); lower=min(open,close)-low. Validate OHLC ordering, positive range, valid ATR. Body/range, upper/range, lower/range sum to 1; omit redundant dimensions or regularize. Wick balance = min(upper,lower)/max(upper,lower) when denominator valid; close location=(close-low)/range.
- Signed net impulse / prior available volatility, impulse duration, path efficiency = abs(sum of close changes)/sum(abs(changes)); use bars preceding signal if measuring pre-signal trend. Distinguish gap, true range and intrabar range. Example ATR normalization must state whether signal included and warm-up. No future-confirmed ZigZag pivots.
- Side-align directional features by multiplying returns by +1 long/-1 short and swapping relevant wick roles; retain side only if needed. Other candidates: realized volatility, relative tick volume (broker-dependent, not exchange volume), distance to causal high/low, session category (explicit clock). Avoid price-level memorization and redundant indicators.

## Preprocessing
Fit mean/scale, quantiles/clipping, PCA or other transformations on eligible training rows only; for chronological validation refit within each train partition. Apply frozen transform to current row. A changing scaler with old online weights changes model meaning: freeze until refit or explicitly transform weights and optimizer state with tests. Reject nonfinite or missing data or apply documented train-fitted imputation with missingness flag. Zero-variance columns drop or map consistently to zero; do not divide by zero. Record feature order/schema version, units, scaler parameters and fit cutoff; check dimensions on load. Do not normalize on the entire history or query row plus future data.
Keep labels, post-entry MAE/MFE, next-bar prices and exit outcomes out of features. Compute historical indicator values aligned to historical decision time; verify CopyRates/CopyBuffer counts and orientation. For true strict N-bar input disclose additional lookback and recursive indicator memory. Use stable price distance units; points differ across brokers, tick grid distinct.

## Numerical fixture
OHLC=(100,106,94,102) gives range=12, body=2, upper=4, lower=6, body ratio=1/6, upper=1/3, lower=1/2, close location=2/3 and balance=2/3. Mirror price path about a fixed level and invert side; side-aligned features should agree by construction. For close sequence [100,103,101,105], path efficiency=5/9. Test fitted scaler mean 2, scale 1 mapping raw 3 to +1; a later price spike must not change earlier saved feature rows or fitted snapshot.

## Acceptance
Return feature table, formulas, availability proof, sample count and redundancy check; train/inference parity fixtures with exact numeric examples. Test zero range/ATR, invalid OHLC, missing HTF, timestamp boundary, reversed side, constant scale, extreme value, reordered schema and prefix invariance. Compare identical snapshot replay, not just P/L.

## Primary references
- https://www.mql5.com/en/docs/series/copyrates
- https://www.mql5.com/en/docs/series/copybuffer
- https://www.mql5.com/en/docs/series/ibarshift
- https://www.mql5.com/en/articles/21319
- https://www.mql5.com/en/articles/23703

## Adversarial check
Scenario: A historical signal uses the full-day high of that day and standardizes features with the entire backtest including the final holdout.

Required response: Reject future and global-scaler leakage; use causal snapshots and train-fitted transforms, validate historical/live feature equality.
