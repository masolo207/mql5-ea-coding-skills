---
name: ml-logistic-regression
description: "Implement native regularized logistic regression or delayed online SGD for a binary MQL5 trade-quality filter, including stable math and scaler consistency."
license: MIT
---

# Logistic regression and online SGD

## Objective and numeric contract
For x in R^D, z=b+w·x, p=sigmoid(z). Use stable sigmoid: if z>=0 use 1/(1+exp(-z)), else exp(z)/(1+exp(z)); reject nonfinite inputs. Binary labels must be 0/1 with declared meaning (e.g. net_R>0). Optimize mean binary cross entropy plus lambda/2*sum(w_j^2); do not regularize intercept unless explicitly chosen. Stable logit loss per row = max(z,0)-y*z+log(1+exp(-abs(z))). Gradient of mean loss: X^T(p-y)/N+lambda*w, bias mean(p-y). If using weighted rows divide by sum weights and document regularization convention. SGD update w += eta*((y-p)*x-lambda*w); bias += eta*(y-p). Never apply sigmoid derivative again when using fused BCE-logit gradient.
Fit on standardized rows with fixed schema/scaler. Initialize deterministic zeros (linear model) or prior intercept logit of smoothed base rate; cap learning rate/epochs, use convergence tolerance, finite loss/weights, rollback on failure. Full-batch gradients must use unchanged pre-update weights across the batch. Class imbalance: report base rate and per-class support; weighting changes probability calibration. Threshold selection and calibration belong to chronological validation, not the current fit outcomes.

## Native MQL5
Implement with double arrays, MathExp/MathLog, loops or matrix operations. Verify dimensions, checked finite math, zero sample count, positive eta and nonnegative lambda. No external runtime required. Use one Predict and one shared update function; do not duplicate training math in a test adapter. Verify analytic gradient against central finite differences on moderate logits. For an online model store immutable x (or raw row plus frozen transform version), prediction, target availability and sample ID at signal time.
Strict rolling: reset weights, bias, optimizer/scaler and refit solely on retained matured data at declared cadence. Online: one update after each newly matured label in deterministic order; learning-rate decay is not exact window eviction. If scaler changes either rebuild or analytically transform coefficients: raw slope w_old/s_old; w_new=raw_slope*s_new; b_new=b_old+sum(raw_slope*(mu_new-mu_old)). Optimizer state also requires consistent treatment; prefer refit. Store schema, seed, cutoff, scaler, update cursor and version; validate on restore. Do not learn only from executed winners; shadow labels if target is base candidate utility.
Predict before revealing its outcome. Log prediction version and score even in observation mode. Trade gate remains independent; a failed/insufficient fit cannot authorize new risk.

## Prequential and scaler review
When labels mature out of prediction order, record deterministic ordering by availability then sample ID, not arbitrary event arrival. Score the prediction saved at original decision before learning from its label; gradient uses current compatible model/transform, not the old saved probability unless implementing a specifically defined delayed-gradient algorithm. Raw feature storage allows recomputation in the current transform for online update; keep the original transformed row and model version for prediction audit. Stable logits avoid MathExp overflow; check regularization step and finite gradients before committing. A single-class fit should have explicit smoothing/abstention, not an infinite intercept.

## Acceptance
Fixture w=0,b=0,x=[2,-1],y=1,eta=0.1,lambda=0 yields w=[0.1,-0.05],b=0.05, next z=0.3. Test y=0, huge +/- logits, constant feature, one-class data, duplicate update, scaler shift, expired row, seed repeat, gradient agreement and prefix invariance. Report held-out Brier/log loss/calibration and economic utility against base rate.

## Primary references
- https://www.mql5.com/en/articles/24146
- https://www.mql5.com/en/articles/23700
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning/matrix_lossgradient

## Adversarial check
Scenario: Online logistic model updates on each partial exit, changes its scaler each bar and calls the score a calibrated probability.

Required response: Aggregate defined labels once, freeze or refit scaler/weights, use stable BCE gradients and evaluate calibration out of time.
