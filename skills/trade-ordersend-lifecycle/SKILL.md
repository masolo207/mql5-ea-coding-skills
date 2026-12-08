---
name: trade-ordersend-lifecycle
description: >-
  Senior guidance for MqlTradeRequest actions, OrderCheck, OrderSend/OrderSendAsync,
  and the fact that OrderSend success means queued—not filled. Use when implementing
  or reviewing .mq5 trade submission at expert level.
---

# Trade OrderSend lifecycle (senior)

## Sources
- Book CHM: Part 6.4 Expert trading chapters
- Reference CHM (`mql5.chm`): `trading.htm`, `ordersend.htm`, `ordersendasync.htm`, `ordercheck.htm`, `mqltraderequest.htm`, `mqltraderesult.htm`, `enum_trade_request_actions.htm`

## TRADE_ACTION_* (must match request fields)

| Action | Meaning |
|---|---|
| `TRADE_ACTION_DEAL` | Immediate market execution request |
| `TRADE_ACTION_PENDING` | Place pending |
| `TRADE_ACTION_SLTP` | Modify open position SL/TP |
| `TRADE_ACTION_MODIFY` | Modify pending parameters |
| `TRADE_ACTION_REMOVE` | Delete pending |
| `TRADE_ACTION_CLOSE_BY` | Close by opposite (hedge) |

Wrong `action` + leftover fields = `TRADE_RETCODE_INVALID` / silent logic bugs.

## Critical OrderSend semantics (reference)

> When sending a market order (`TRADE_ACTION_DEAL`), a successful `OrderSend()` **does not mean the order was executed**. `true` only means the order was successfully placed into the trade system for execution.

Senior EA rule: treat send success as **acceptance**, then confirm via:
- `OnTradeTransaction` (`TRADE_TRANSACTION_REQUEST` + deal/order/position txs)
- and/or live position/order/history reconciliation

## Recommended pipeline

```text
ZeroMemory(request) / explicit field init
→ fill action-specific fields only
→ normalize volume/price/stops to symbol constraints
→ OrderCheck → inspect MqlTradeCheckResult (margin preview + retcode)
→ OrderSend / OrderSendAsync
→ classify retcode (see trade-error-handling-requotes)
→ if async or market deal: wait/correlate request_id & tickets in OnTradeTransaction
→ never open a second intent while first is PENDING_CONFIRM
```

## OrderSendAsync

- For HFT-style non-blocking sends; does **not** make the server faster
- Early result often centers on `retcode` + `request_id`
- Pair with `OnTradeTransaction` (`request`/`result` params on `TRADE_TRANSACTION_REQUEST`)

## Senior checklist

- [ ] `action` set deliberately; unused fields cleared
- [ ] `type_filling` allowed by symbol (`SYMBOL_FILLING_MODE`)
- [ ] magic set; comments stable/short
- [ ] deviation policy explicit
- [ ] `OrderCheck` used for sizing/margin dry-run, not as a substitute for send
- [ ] UI/manual trades can also emit transactions — filter by magic/symbol/position
