---
name: optimization-frames-api
description: >-
  Drive MT5 optimization with FrameAdd/FrameNext/FrameFilter/FrameInputs and
  ParameterGetRange/SetRange from OnTesterInit/OnTesterPass/OnTesterDeinit.
---

# Optimization frames API

## Roles

| Handler | Role |
|---|---|
| `OnTesterInit` | Master process setup; optionally constrain parameter ranges |
| `OnTester` | Slave pass returns custom criterion score |
| `OnTesterPass` | Master receives frames during optimization |
| `OnTesterDeinit` | Master cleanup / aggregate outputs |

## Frame API

`FrameAdd` (from passes) → `FrameFilter` / `FrameFirst` / `FrameNext` / `FrameInputs` on master.

Use frames to transfer custom metrics, curves, or diagnostics beyond built-in stats (`TesterStatistics`).

## Senior practices

1. Keep frame payloads compact
2. `ParameterSetRange` to prune insane combinatorial spaces
3. Deterministic packing format (version tag first)
4. Do not assume UI availability on agents

## Sources

`optimization_frames.htm`, `frameadd.htm`, `framenext.htm`, `parametersetrange.htm`, `ontesterinit.htm`, `testing.htm`, book 6.5.9–6.5.11
