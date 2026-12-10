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

1. Use a simple explicit account-mode branch; abstract only when complexity warrants it. Same-symbol netting strategies cannot have separate native SL/TP. Require exclusive ownership or an explicitly designed virtual ledger; magic alone cannot isolate aggregated exposure.
2. Magic+symbol filters where applicable; in hedging pin ticket, in netting verify symbol ownership across deals and external/manual exposure. Do not modify or close foreign positions.
3. Partial close volume math must consider existing close orders (`CLOSE_ORDER_EXIST`)
4. Backtests on one mode do not prove the other

## Sources

`6_3_5_account_netting_hedge.htm` (book), `accountinformation.htm`, `enum_trade_return_codes.htm`, `positionproperties.htm`, `ctradepositioncloseby.htm`

Primary reference: https://www.mql5.com/en/book/automation/account/account_netting_hedge . See multi-strategy-portfolio for independent module contracts.
