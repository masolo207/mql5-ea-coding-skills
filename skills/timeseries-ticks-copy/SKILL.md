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
3. Loop with `IsStopped()` until rebuilt/synchronized or timeout
4. `CopyRates` / `CopyTicks` / `CopyTicksRange` / `CopySeries` / `CopyBuffer`
5. Check returned count; apply `TerminalInfoInteger(TERMINAL_MAXBARS)` expectations

## Indexing

Default arrays left→right; timeseries often used as series (index 0 = current). Be explicit.

## Multi-symbol

Other symbols may need Market Watch selection + history warm-up before trading/testing (see multi-symbol + tester skills).

## Sources

`timeseries_access.htm`, `bufferdirection.htm`, `series.htm`, `copyrates.htm`, `copyticks.htm`, `copyseries.htm`, `symbolissynchronized.htm`, book 5.3.*
