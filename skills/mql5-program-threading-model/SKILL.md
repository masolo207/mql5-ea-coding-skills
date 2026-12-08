---
name: mql5-program-threading-model
description: >-
  Apply MetaTrader program threading rules: EA/script/service isolation vs
  per-symbol indicator threads, event delivery, and forbidden cross-type APIs.
---

# MQL5 program threading model

## Rules that change architecture

- Each EA/script/service: **own thread**
- All indicators on a **symbol** share **one** thread → one hung indicator freezes all indicators on that symbol
- Indicator-only APIs are forbidden in EAs/scripts (and vice versa for trading in indicators)
- Services are chartless and do not receive chart/trade UI events the same way

## Design implications

1. Heavy indicator math belongs in indicators; EAs consume via handles/`CopyBuffer`
2. Do not run tight empty loops waiting for data without `IsStopped` / sleep/timer patterns appropriate to program type
3. Libraries inherit caller restrictions
4. Multi-symbol EAs still run on one EA thread—budget work per event

## Sources

`running.htm`, `event_fire.htm`, `runtime.htm`, book 5.1.*
