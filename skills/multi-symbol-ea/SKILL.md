---
name: multi-symbol-ea
description: >-
  Build multi-symbol Expert Advisors that trade instruments beyond the chart
  symbol, including Market Watch selection and symbol data sync. Use for basket,
  portfolio, correlation, or multi-pair EAs.
---

# Multi-symbol Expert Advisors

## Facts

- An EA runs on one chart but may trade **any Market Watch symbol**
- Other symbols need selection/sync before reliable ticks/rates/trading
- Digits, stops, sessions, filling, and margin differ per symbol — never reuse chart-symbol constants globally

## Pattern

1. Maintain an explicit symbol list (inputs or universe builder)
2. Ensure each symbol is selected in Market Watch and synced
3. Per symbol: cache `SymbolInfo*` constraints (digits, volumes, filling, sessions)
4. Trade loop / event handlers dispatch per-symbol state machines
5. In tester, enable needed symbols and mind multicurrency sync limits

## Agent rules

- Prefix logs with symbol
- Isolate per-symbol positions/orders with magic filters
- Do not block the whole portfolio on one symbol’s data wait forever without timeout/backoff

## Book sources

`6_4_38_experts_multisymbol.htm`, `6_1_2_symbols_select.htm`, `6_1_4_symbols_sync.htm`, `6_1_symbols.htm`, `5_3_1_timeseries_symbol_period.htm`
