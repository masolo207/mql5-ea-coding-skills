---
name: symbol-sessions-margin-tradeperm
description: >-
  Symbol-level preflight: trade mode, sessions, stops/freeze, margin rates, and
  normalization via SymbolInfo*/CSymbolInfo before OrderSend.
---

# Symbol sessions, margin & trade permissions

Complement **account/terminal** gates (`trade-permission-guards`) with **per-symbol** checks.

## Checklist

- `SYMBOL_TRADE_MODE` (disabled / close-only / long-only / short-only)
- Quote vs trade sessions (`SymbolInfoSessionQuote/Trade`)
- Stops level, freeze level, tick size/value, digits
- Volume min/max/step/limit
- Filling & expiration flags
- Margin rates + `OrderCalcMargin` / `CAccountInfo::FreeMarginCheck` / `MaxLotCheck`
- `CSymbolInfo.RefreshRates` + `NormalizePrice` before pricing requests

## Sources

`marketinformation.htm`, `marketinfoconstants.htm`, `csymbolinfo.htm`, `caccountinfo.htm`, book 6.1.* / 6.3.7
