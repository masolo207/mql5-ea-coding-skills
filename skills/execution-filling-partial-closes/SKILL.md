---
name: execution-filling-partial-closes
description: >-
  Handle filling modes, INVALID_FILL, partial closes, close-by, and close-order
  conflicts (CLOSE_ORDER_EXIST / INVALID_CLOSE_VOLUME) for senior EA execution.
---

# Execution filling & partial closes (senior)

## Filling

Set `type_filling` from symbol fill flags (`SYMBOL_FILLING_FOK/IOC/RETURN`). Prefer `CTrade.SetTypeFillingBySymbol` when using StdLib.

`TRADE_RETCODE_INVALID_FILL` (10030) ⇒ filling mode not allowed — recompute, do not retry same request.

## Partials & closes

- Normalize volumes to min/step/max; avoid uncloseable dust
- `DONE_PARTIAL` ⇒ reconcile remaining volume from position APIs
- Hedge close-by: `TRADE_ACTION_CLOSE_BY` / `CTrade.PositionCloseBy`
- Watch `CLOSE_ORDER_EXIST` (10039) and `INVALID_CLOSE_VOLUME` (10038) when close orders already reduce the position

## Sources

`enum_trade_return_codes.htm`, book `6_4_5_*`, `6_4_17_*`, `6_4_18_*`, `6_1_15_*`, `ctradepositionclosepartial.htm`
