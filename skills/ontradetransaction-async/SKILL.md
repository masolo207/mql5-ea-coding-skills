---
name: ontradetransaction-async
description: >-
  Implement senior-grade OnTradeTransaction state machines using ENUM_TRADE_TRANSACTION_TYPE
  and MqlTradeTransaction fields, including TRADE_TRANSACTION_REQUEST correlation.
  Use for async fills, pending activation, and robust EA trade state.
---

# OnTradeTransaction & async flow (senior)

## Handler signature

```cpp
void OnTradeTransaction(const MqlTradeTransaction& trans,
                        const MqlTradeRequest& request,
                        const MqlTradeResult& result);
```

## Transaction types (`ENUM_TRADE_TRANSACTION_TYPE`)

| Type | Meaning |
|---|---|
| `ORDER_ADD/UPDATE/DELETE` | Active order list changes |
| `DEAL_ADD/UPDATE/DELETE` | History deals change |
| `HISTORY_ADD/UPDATE/DELETE` | Orders moved/changed in history |
| `POSITION` | Position changed **not** as a direct deal-exec note (server-side SLTP etc.) |
| `REQUEST` | Server finished processing a request — analyze **request/result** params |

### Nuance (reference)

Position change caused by deal execution does **not** necessarily produce `TRADE_TRANSACTION_POSITION`. Follow `DEAL_ADD` + position APIs.

For `TRADE_TRANSACTION_REQUEST`, primarily trust `type` on `trans` and then inspect `request`/`result` (incl. `request_id` / retcode).

## Illustrative market-buy timeline (not guaranteed arrival order)

request accepted → order add → order delete (filled) → history add → deal add → position exists

Design the state machine for **partial / out-of-order** arrivals under load.

## MqlTradeTransaction fields to use

`deal`, `order`, `symbol`, `type`, `order_type`, `order_state`, `deal_type`, prices/SL/TP/volume, `position`, `position_by`

## Senior patterns

1. Intent table: local_id → magic/symbol/side/volume/`request_id`/order/deal/position
2. Advance on txs; periodically reconcile with `PositionsTotal`/`OrdersTotal`/history
3. On timeout mark intent unresolved and keep its reservation; reconcile orders/deals/positions/history before release or resend. Never treat expiry of a local timer as proof of nonexecution.
4. Filter foreign magic / manual GUI trades
5. `OnTrade` as coarse wakeup to snapshot-diff if needed. Keep handlers bounded: transaction queue is finite (1024); expensive work can lose older notifications. Reconstruct from account/history after restart or suspected overflow.

## Sources

`ontradetransaction.htm`, `mqltradetransaction.htm`, `enum_trade_transaction_type.htm`, `ordersendasync.htm`, book 6.4.33–6.4.37

Primary reference: https://www.mql5.com/en/docs/event_handlers/ontradetransaction . Test permuted transactions, duplicate notifications, partial fill, missing event and restart; the reconciled state must agree with the account.
