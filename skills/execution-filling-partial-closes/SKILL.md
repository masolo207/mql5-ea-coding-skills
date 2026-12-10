---
name: execution-filling-partial-closes
description: >-
  Handle filling modes, INVALID_FILL, partial closes, close-by, and close-order
  conflicts (CLOSE_ORDER_EXIST / INVALID_CLOSE_VOLUME) for senior EA execution.
---

# Execution filling & partial closes (senior)

## Filling

Select legal `ENUM_ORDER_TYPE_FILLING` using order action/type, execution mode and symbol flags. `SYMBOL_FILLING_FOK`, `SYMBOL_FILLING_IOC` and `SYMBOL_FILLING_BOC` are flags; there is no `SYMBOL_FILLING_RETURN` flag. `ORDER_FILLING_RETURN` is a filling enum, not a symbol flag.

For market orders:
- Request/Instant execution: FOK and IOC are permitted by execution mode; RETURN also permitted.
- Market execution: FOK/IOC according to symbol flags; RETURN prohibited.
- Exchange execution: FOK/IOC according to flags; RETURN permitted.

For ordinary pending orders use RETURN regardless of execution mode (BOC is a distinct passive limit/stop-limit policy when specifically supported/requested). Do not apply a market-order helper blindly to pending orders. With CTrade, check SetTypeFillingBySymbol return and action-specific constraints; FOK preference when both flags are set may differ from intended IOC policy. Use OrderCheck and inspect actual server result.

`TRADE_RETCODE_INVALID_FILL` (10030) ⇒ filling mode not allowed — recompute, do not retry same request.

## Partials & closes

- Normalize volumes to min/step/max; avoid uncloseable dust
- `DONE_PARTIAL` ⇒ reconcile remaining volume from position APIs
- Hedge close-by: `TRADE_ACTION_CLOSE_BY` / `CTrade.PositionCloseBy`
- Watch `CLOSE_ORDER_EXIST` (10039) and `INVALID_CLOSE_VOLUME` (10038) when close orders already reduce the position

## Sources

`enum_trade_return_codes.htm`, book `6_4_5_*`, `6_4_17_*`, `6_4_18_*`, `6_1_15_*`, `ctradepositionclosepartial.htm`

Primary references: https://www.mql5.com/en/docs/constants/tradingconstants/orderproperties and https://www.mql5.com/en/docs/constants/environment_state/marketinfoconstants . Test Market Execution with IOC only, FOK only, both, no allowed immediate policy, and ordinary pending placement. Partial fill must not blindly resubmit requested volume.
