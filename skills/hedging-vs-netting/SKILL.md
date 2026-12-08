---
name: hedging-vs-netting
description: >-
  Port EAs across ACCOUNT_MARGIN_MODE netting vs hedging, including close-by,
  LIMIT_POSITIONS behavior, HEDGE_PROHIBITED, and position selection rules.
---

# Hedging vs netting (senior)

## Detect

Use `AccountInfoInteger(ACCOUNT_MARGIN_MODE)` (and related account properties / `CAccountInfo::MarginMode`).

## Behavioral matrix

| Concern | Netting | Hedging |
|---|---|---|
| Positions per symbol | One aggregated | Many tickets |
| Select | Often by symbol | By ticket / magic |
| Reverse | Updates same position | May open opposite |
| Close-by | N/A | `TRADE_ACTION_CLOSE_BY` |
| `LIMIT_POSITIONS` | Counts open positions | Counts positions **+** pendings |
| `HEDGE_PROHIBITED` | N/A | May block opposite side |

Also watch `ACCOUNT_FIFO_CLOSE` → `TRADE_RETCODE_FIFO_CLOSE`.

## Senior rules

1. Abstract `IPositionGate` with netting/hedge implementations
2. Magic+symbol filters everywhere; on hedge also pin ticket
3. Partial close volume math must consider existing close orders (`CLOSE_ORDER_EXIST`)
4. Backtests on one mode do not prove the other

## Sources

`6_3_5_account_netting_hedge.htm` (book), `accountinformation.htm`, `enum_trade_return_codes.htm`, `positionproperties.htm`, `ctradepositioncloseby.htm`
