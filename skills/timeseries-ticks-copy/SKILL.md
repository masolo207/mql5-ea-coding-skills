---
name: timeseries-ticks-copy
description: >-
  Senior timeseries access: HCC/HC pipeline, synchronization waits, CopyRates/CopyTicks/
  CopySeries, SeriesInfoInteger, and IsStopped-friendly history loading.
---

# Timeseries & ticks (senior)

## How MetaTrader builds data (reference)

Server minute blocks → terminal `.hcc` intermediate → timeframe `.hc` timeseries prepared on demand → RAM cached, may unload.

Programmatic access shares that pipeline with charts. Cold symbols/TFs need **wait-for-sync**, not one-shot copy.

## Senior load pattern

1. `SymbolSelect` + ensure not unknown symbol
2. Probe `SeriesInfoInteger` (`SERIES_FIRSTDATE`, `SERIES_TERMINAL_FIRSTDATE`, `SERIES_SERVER_FIRSTDATE`, sync flags)
3. In an EA event handler, defer work when not synchronized; retry on later tick/timer with bounded deadline and IsStopped checks. Do not block OnTick with polling or Sleep loops. A bounded startup wait is only appropriate if event and tester semantics allow it.
4. `CopyRates` / `CopyTicks` / `CopyTicksRange` / `CopySeries` / `CopyBuffer`
5. Check returned count; apply `TerminalInfoInteger(TERMINAL_MAXBARS)` expectations

## Indexing

CopyRates/CopyBuffer copy oldest requested elements to the start of physical memory; logical indexing depends on AS_SERIES. Explicitly set/document orientation and check exact copy count. Never reuse stale arrays after failed/partial copy. Tick arrays are oldest-first. For all-tick processing retain the inclusive last millisecond plus consumed count and verify overlap; do not skip equal-millisecond ticks by blindly adding one. See tick-level-signal-detection and lookahead-bias-prevention.

## Multi-symbol

Other symbols may need Market Watch selection + history warm-up before trading/testing (see multi-symbol + tester skills).

## Sources

`timeseries_access.htm`, `bufferdirection.htm`, `series.htm`, `copyrates.htm`, `copyticks.htm`, `copyseries.htm`, `symbolissynchronized.htm`, book 5.3.*

Primary references: https://www.mql5.com/en/docs/series/copyrates and https://www.mql5.com/en/docs/series/copyticks .
