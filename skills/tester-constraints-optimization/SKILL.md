---
name: tester-constraints-optimization
description: >-
  Senior Strategy Tester guidance: tick modes, multicurrency sync, function limits,
  tester_* input properties, OnTester/frames, and optimization-safe I/O.
---

# Tester constraints & optimization (senior)

## Tick / modeling notes (reference)

- **Every tick** — most accurate, slowest; validate “too good” results from coarse modes here
- **1 minute OHLC** / **Open prices only** — faster; unsuitable for many intrabar strategies

## Multicurrency

Preselect symbols in Market Watch and ensure history before test. Agents generate ticks locally; history is requested/packed from terminal.

## Limits & I/O

- Many network/UI/calendar-live features unavailable or limited
- During optimization/forward: be careful with files; use patterns gated by `MQLInfoInteger(MQL_OPTIMIZATION)` / `MQL_TESTER` / `MQL_FORWARD`
- Prefer `FILE_COMMON` carefully and deterministic artifact names

## `#property` tester inputs (reference)

- `tester_indicator` — ensure custom indicators shipped to agents
- `tester_file` — input files for agents
- `tester_library` — dll/ex5 libraries required

## Optimization API

`OnTester`, `OnTesterInit`/`Pass`/`Deinit`, `FrameAdd`/`FrameNext`/`FrameFilter`/`FrameInputs`, `ParameterGetRange`/`ParameterSetRange`, `TesterStatistics`, `TesterStop`.

## Sources

`testing.htm`, `optimization_frames.htm`, `ontester.htm`, `statistics.htm`, book 6.5.*
