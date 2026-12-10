---
name: ea-performance-profiling
description: "Use when an existing EA is slow, backtests or optimizations take too long, OnTick latency is high, or memory/logging overhead is suspected."
license: MIT
---

# Measure-first performance engineering

## Baseline
Freeze source/build, symbol/timeframe, dates, tick mode, input file, agent/CPU configuration, visualization, cache state and logs. Capture repeat runs and median elapsed time, tick count, trades and signal trace. Distinguish compiler profiling from tester wall time; do not compare cold history download to warm execution. Use MetaEditor profiler on live chart or historical data, nonvisual tester for computation, and scoped GetMicrosecondCount deltas for targeted hot paths. Sampling attribution is evidence of time distribution, not exact per-call timings.

## Optimize in causal order
- Move invariant calculations and indicator handle construction out of hot path, release handles on deinit where supported; check readiness and retain data-invalid state. Copy only required bars/buffers, reuse bounded buffers, avoid repeated full history scans (incremental cursor with recovery). Use stable per-symbol/timeframe bar keys; only gate a computation by new bar when its semantics are bar-close, never gate tick-sensitive SL/trailing/news/risk logic accidentally.
- Avoid synchronous networking, Sleep loops, mass chart object updates, per-tick string formatting/files and redundant SymbolInfo calls in OnTick. Batch diagnostics outside critical path; avoid expensive work in OnTradeTransaction (finite queue).
- Prefer clear loops and simple data structures over speculative class hierarchies. Avoid changing signal timeframe, tick generation mode or event timing just to claim speed. Preserve validation/ownership protections.
- Optimization runs: disable purely cosmetic visualization/logging only if not part of behavior; isolate per-agent artifacts, avoid shared writable filenames; don't use coarse tick mode as proof of real-tick equivalence. Record cache effect.
- Verify after each change against frozen baseline: same signal keys, side, volume, request SL/TP, and comparable deals under deterministic same-feed/same-execution simulation. Explain any numerical tolerance before using it. Performance gain requires measurements; no invented percentages.

## Acceptance
Hotspot evidence, small patch, repeated before/after timings with environment, exact signal parity or explained approved semantic change, compile and tester status. If no profiler/terminal, provide unverified candidate changes rather than measured speedup.

## Primary references
- https://www.metatrader5.com/en/metaeditor/help/development/profiling
- https://www.mql5.com/en/docs/common/getmicrosecondcount
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction

## Adversarial check
Scenario: A slow EA checks trailing stops every tick; agent moves all OnTick logic behind a new-bar gate.

Required response: Reject semantic change; isolate bar-only calculations, retain tick-sensitive exit/risk handling, measure and compare traces.
