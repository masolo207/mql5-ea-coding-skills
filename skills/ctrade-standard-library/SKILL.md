---
name: ctrade-standard-library
description: >-
  Use MQL5 Standard Library trade classes (CTrade, CPositionInfo, COrderInfo,
  CDealInfo, CHistoryOrderInfo, CSymbolInfo, CAccountInfo, CTerminalInfo) for
  senior-quality EA execution layers.
---

# CTrade & Trade Standard Library

## Include

`#include <Trade/Trade.mqh>` (and related `Include\Trade\*` headers).

## Classes

| Class | Role |
|---|---|
| `CTrade` | Send/modify/close; async mode; filling helpers |
| `CPositionInfo` | Select/read positions; StoreState/CheckState |
| `COrderInfo` | Pending orders |
| `CHistoryOrderInfo` / `CDealInfo` | History |
| `CSymbolInfo` | RefreshRates, NormalizePrice, fill/stops/sessions |
| `CAccountInfo` | Margin/free-margin/max-lot checks; margin mode |
| `CTerminalInfo` | Trade allowed, DLL allowed, connection |

## CTrade senior setup

```text
trade.SetExpertMagicNumber(magic);
trade.SetDeviationInPoints(slippage);
trade.SetTypeFillingBySymbol(symbol);  // prefer over blind filling enum
trade.SetMarginMode();                 // align with account
trade.SetAsyncMode(false/true);        // if true, still handle transactions
```

Use `Buy`/`Sell`/`PositionClosePartial`/`PositionCloseBy` / pending helpers, then always inspect `ResultRetcode()` / `CheckResultRetcode()`.

## When to use vs raw OrderSend

- **Use CTrade** for speed of correct request assembly + consistent logging (`PrintRequest`/`PrintResult`)
- **Still understand raw requests** — Standard Library is not a substitute for retcode/transaction mastery
- Custom HFT / exotic request shaping may stay on raw `MqlTradeRequest`

## Sources

`tradeclasses.htm`, `ctrade.htm`, `cpositioninfo.htm`, `csymbolinfo.htm`, `caccountinfo.htm`, `cterminalinfo.htm`
