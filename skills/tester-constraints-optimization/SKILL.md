---
name: tester-constraints-optimization
description: >-
  Senior Strategy Tester guidance: tick modes, multicurrency sync, function limits,
  tester_* input properties, OnTester/frames, and optimization-safe I/O.
---

# Tester constraints & optimization (senior)

## Tick / modeling notes (reference)

- **Every tick based on real ticks** — preferred validation for intrabar strategies when history is available; verify coverage and possible generated fallback. **Every tick** generates modeled ticks and is distinct from real ticks.
- **1 minute OHLC** / **Open prices only** — faster; unsuitable for many intrabar strategies

## Multicurrency

Preselect symbols in Market Watch and ensure history before test. Agents generate ticks locally; history is requested/packed from terminal.

## Limits & I/O

- Many network/UI/calendar-live features unavailable or limited
- During optimization/forward: be careful with files; use patterns gated by `MQLInfoInteger(MQL_OPTIMIZATION)` / `MQL_TESTER` / `MQL_FORWARD`
- Default files are agent-local. Use FILE_COMMON only with explicit need and collision-free naming/coordination; never assume cloud or remote agents share the local folder.

## `#property` tester inputs (reference)

- `tester_indicator` — ensure custom indicators shipped to agents
- `tester_file` — input files for agents
- `tester_library` — dll/ex5 libraries required

## Optimization API

`OnTester`, `OnTesterInit`/`Pass`/`Deinit`, `FrameAdd`/`FrameNext`/`FrameFilter`/`FrameInputs`, `ParameterGetRange`/`ParameterSetRange`, `TesterStatistics`, `TesterStop`.

## Sources

`testing.htm`, `optimization_frames.htm`, `ontester.htm`, `statistics.htm`, book 6.5.*

Primary references: https://www.mql5.com/en/book/automation/tester/tester_ticks and https://www.mql5.com/en/docs/runtime/testing . Record actual tester model, costs and coverage. Do not claim fidelity from coarse mode. See walk-forward-validation and backtest-overfitting-prevention for research methodology.
