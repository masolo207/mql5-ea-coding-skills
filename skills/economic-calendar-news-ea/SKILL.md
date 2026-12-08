---
name: economic-calendar-news-ea
description: >-
  Use the MQL5 economic calendar for news filters/trading and transfer a calendar
  cache into the Strategy Tester. Use when coding news-aware Expert Advisors.
---

# Economic calendar for EAs

## Online vs tester

Calendar APIs are oriented to **online** terminal data. For tester use, build a **cache** (file/SQLite) in live mode and consume that cache in tests.

## EA usages

- News filter (block entries N minutes around high-impact events)
- News trading (enter on release / volatility capture)
- Country/currency/importance filters

## Agent rules

1. Separate “calendar provider” interface: live API vs cache reader
2. Align event times with server/trading time carefully
3. Do not assume calendar availability during optimization agents without embedding cache

## Book sources

`7_3_calendar.htm`, `7_3_1_calendar_overview.htm`–`7_3_10_calendar_filter_custom.htm`, `7_3_11_calendar_cache_tester.htm`, `7_3_12_calendar_trading.htm`
