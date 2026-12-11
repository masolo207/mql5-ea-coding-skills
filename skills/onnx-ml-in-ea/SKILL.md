---
name: onnx-ml-in-ea
description: >-
  Embed ONNX models in MQL5 EAs (OnnxCreate/Run/Release, shapes/types, tester
  validation). Use for ML signal inference inside MetaTrader 5.
---

# ONNX ML inference in EAs

## Capabilities

MQL5 can load `.onnx` models and run inference in strategies, with Strategy Tester validation paths—without external runtimes in the trading loop.

## Core API

- `OnnxCreate` / `OnnxCreateFromBuffer` → session
- `OnnxGetInput*` / `OnnxGetOutput*` + `OnnxSetInputShape` / `OnnxSetOutputShape`
- `OnnxRun` → `OnnxRelease`

Automatic type conversion exists when parameter types differ from model types—still validate shapes explicitly.

## Senior practices

1. Keep feature engineering identical between training and EA
2. Ship model via resources/buffer or `tester_file` for agents
3. Fail closed if session create/run fails
4. Benchmark `OnnxRun` cost vs tick/timer cadence
5. Separate ML signal module from execution (`oop-ea-architecture`)

## Sources

`onnx.htm`, `onnx_intro.htm`, `onnx_mql5.htm`, `onnx_test.htm`, `onnxcreate.htm`, `onnxrun.htm`

## Scope boundary
ONNX execution is inference, not native online fitting. For a self-training EA without model files or Python, route to native-ml-mql5 and ml-rolling-window-training. Do not represent OnnxRun as a weight-update API.
