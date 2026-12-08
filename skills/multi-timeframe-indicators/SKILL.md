---
name: multi-timeframe-indicators
description: >-
  Use indicators and timeseries on alternate symbols/timeframes with correct
  bar alignment (iBarShift / Copy*). Use for HTF confirmation, LTF execution,
  and avoiding lookahead bias in MQL5 EAs.
---

# Multi-timeframe & multi-symbol indicator use

## Core idea

Handles may be created for **any symbol/period**, not only the chart’s. Higher-timeframe (HTF) values must be aligned to the current bar time without peeking into the future.

## Alignment pattern

1. Take current bar open time on working TF
2. Map to HTF index via `iBarShift` / copy-by-time forms
3. Read **closed** HTF bar(s) when strategy forbids partial-bar lookahead
4. Wait for auxiliary series/indicator readiness on that symbol/TF

## Pitfalls

- Using index `0` on HTF as “same moment” as LTF index `0` (usually false for closed-bar logic)
- Ignoring Sunday/session gaps and missing bars
- Mixing series and non-series indexing across buffers

## Book sources

`5_5_5_indicators_multitimeframe.htm`, `5_4_16_indicators_multisymbol.htm`, `5_4_17_indicators_newbars.htm`, `5_3_5_timeseries_ibarshift.htm`, `5_3_6_timeseries_copy_funcs_overview.htm`
