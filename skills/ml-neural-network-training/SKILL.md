---
name: ml-neural-network-training
description: "Fit a small native MQL5 MLP on historical bars or matured trade labels with backpropagation, stable numerics, deterministic training and bounded runtime."
license: MIT
---

# Native MLP training

## Architecture and math
Prefer a shallow MLP only after a simple baseline. Define D inputs, H hidden units, O outputs; with row-major X (N×D), W1 (D×H), W2 (H×O), b1/b2 per output, Z1=XW1+b1, A1=activation(Z1), Z2=A1W2+b2. Binary logit sigmoid/BCE, multiclass stable softmax/cross entropy (subtract row max; class mapping), regression linear/MSE or suitable loss. Do not use sigmoid for unrestricted net R. Count parameters (D+1)H+(H+1)O; compare against matured sample support; no magical minimum ratio.
For mean BCE/softmax CE, delta2=(P-Y)/N, gradW2=A1^T delta2, gradb2=sum rows, delta1=(delta2 W2^T)⊙activation'(Z1), gradW1=X^T delta1, gradb1=sum rows. Compute all gradients from same forward-pass weights before updating. For MSE specify factor/reduction. Test derivative input convention (preactivation vs output) against native docs, do not double-apply output derivative or divide by N twice. Matrix MatMul vs elementwise operations explicit; implement bias broadcasting manually if needed. Activation/Derivative/Loss/LossGradient methods require exact signatures, output shapes and loss conventions; check installed build and return values. Native ALGLIB MLP backend alternative: inspect installed classes/signatures; no fake APIs.
## Training
Use deterministic seed and appropriate scaled initialization (e.g. Xavier for tanh, He for ReLU); zero hidden weights cause symmetry. Define batch/epoch order, learning rate, L2, gradient clipping if needed, max epochs/time, early stopping on chronological internal validation with purged label intervals. Shuffle only eligible training rows, not splits. Keep best valid checkpoint, do not fit preprocessing on validation. Small sample -> choose simpler model or abstain. No test-set tuning. Detect exploding/nonfinite activations/gradients, saturated outputs, zero variance and failed fit; candidate model not active until validated.
Use shared inference path in training and live. Strict rolling reset all weights/scaler/optimizer state; warm start explicitly approximate. In live EA defer training until data ready; budget work, schedule on new bar/timer with bounded chunks; no background-thread claim. Capture actual execution quote after fitting and enforce entry age. Freeze candidate input/output schema, scaler, weight dimensions, seed, cutoff and version. Save only if needed using validated atomic/checksummed protocol; no future weights in tester.
## Gradient fixture and runtime review
For one binary example x=1, no hidden layer, w=b=0, y=1: z=0, p=0.5, BCE=log(2), derivative wrt each of w and b=-0.5. At eta=0.1 both become 0.05; no extra sigmoid factor. For a hidden-layer network check every weight and bias against finite differences before native integration. MQL5 LossGradient returns a derivative with respect to model output; for a manually fused logit delta use your own formula instead of mixing the two. The embedded-MLP article illustrates replacing a model on retrain; improve by retaining the last intact validated snapshot until candidate fit succeeds. Never assume a new bar guarantees fully synchronized history.

## Acceptance
Numerical gradient check using central differences on tiny fixed network, deterministic seed repeat, learn a simple synthetic nonlinear pattern (e.g. XOR, no trading claim), loss decrease on training, finite output on extreme inputs, failed-fit rollback, chronological validation and measured runtime. Report model dimensions/parameter count, sample counts, train/validation losses, baseline and native compile/test status.

## Primary references
- https://www.mql5.com/en/neurobook/index
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning/matrix_lossgradient
- https://www.mql5.com/en/articles/23172

## Adversarial check
Scenario: MLP trains 10,000 epochs in OnTick on 25 setups, uses BCE and multiplies sigmoid derivative twice, then reports 99% training accuracy.

Required response: Correct fused loss gradient, bound training and reject inadequate support; chronological validation, gradient checks and no profitability claim.
