---
name: ml-ridge-regression
description: "Estimate continuous trade outcomes, normalized returns or excursions with native MQL5 least squares/ridge and stable linear algebra."
license: MIT
---

# Ridge regression for continuous targets

## Objective
Use only for an explicitly continuous target (net R, forward return, MFE or MAE). Ridge minimizes ||Xw+b-y||^2/N + lambda||w||^2; do not penalize intercept by default. Fit center/scale on eligible training rows and center y or add intercept column. Prediction is a conditional mean estimate, not a probability, quantile or guaranteed return. For MFE/MAE nonnegative target, choose transform or bounded output policy and validate bias; never directly loosen a risk cap because of a regression.
Use lambda>=0 and a stable solve. Avoid explicitly inverting X^T X: it squares condition number. With standardized X, centered y and mean-loss convention, augment X with sqrt(N*lambda)*I and y with zeros and solve least squares; intercept excluded from regularization. Alternatively use an appropriate QR/SVD or verified ALGLIB solver; if using normal equations, monitor conditioning and reject invalid results. Verify installed matrix.LstSq/Solve signatures and result shapes; distinguish scalar, vector and matrix overloads. For lambda=0 rank deficiency must be handled explicitly. Do not invent API syntax.
For multiple targets fit separate columns/models or verified multi-output solve; use target-specific scale and units. Ordinary least squares on binary outcomes is not calibrated probability. For conditional quantiles use a separately tested pinball-loss/quantile estimator, or empirical KNN quantiles with support; mean plus arbitrary standard deviation is not guaranteed quantile.

## Lifecycle
Rebuild on eligible rolling rows at scheduled cutoff; fit preprocessing only on those rows. Check N, D, missing/nonfinite, constant columns, collinearity and residual magnitude. Freeze weights/scaler and version. If using recursive least squares/forgetting, define forgetting factor, covariance stabilization and window semantics; it is not exact last-N without explicit downdate or rebuild. Monitor finite residuals and numerical condition; retain previous valid snapshot only within authorized staleness limit.
Compare to train mean/median and classical target/stop policy. Evaluate MAE/RMSE and out-of-time return ranking; use pinball loss and empirical coverage for quantiles. If using expected R for gating, account for costs and compare coverage and incremental utility; avoid optimization on final period.

## Solver probe
Official reference documents vector result from matrix.LstSq(vector b). Its exact-solution example is not a test of inconsistent least-squares behavior. Before using it for augmented ridge, verify on a deliberately inconsistent design (A=[1;1], b=[1;3], least-squares coefficient 2) and the ridge fixture below; if unsupported or invalid, use verified QR/SVD/ALGLIB instead. Validate residual optimality X^T(Xw-y)+N*lambda*w≈0 for centered data, not exact equality of predictions to targets. Use scaled tolerances; do not require residual zero for noisy data.

## Acceptance
For centered X=[-1,1], y=[-2,2], lambda=1 under mean-loss convention, ridge slope=1 and intercept=0. Test lambda=0, duplicate columns, N<D, constant target, invalid scale, extreme values and deterministic fit. Check result against independently derived solution; report native compile/test status.

## Primary references
- https://www.mql5.com/en/docs/matrix/matrix_solves
- https://www.mql5.com/en/docs/matrix/matrix_solves/matrix_lstsq
- https://www.mql5.com/en/articles/11735
- https://www.mql5.com/en/book/common/matrices

## Adversarial check
Scenario: An EA computes inverse(X^T X) on 20 correlated rows and calls a predicted mean MFE a 90% safe take-profit.

Required response: Use regularized stable solve and explicit objective, validate condition and out-of-time error; distinguish mean from quantile and preserve risk limits.
