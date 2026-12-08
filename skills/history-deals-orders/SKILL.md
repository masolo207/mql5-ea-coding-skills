---
name: history-deals-orders
description: >-
  Select and walk history orders/deals with HistorySelect*, deal entry types, and
  position-based history; reconcile after transactions for senior recovery/PnL.
---

# History deals & orders (senior)

## Selection

- `HistorySelect(from,to)`
- `HistorySelectByPosition(position_id)`
- `HistoryOrderSelect` / `HistoryDealSelect` variants as needed

Then iterate tickets + `HistoryDealGet*` / `HistoryOrderGet*`, or use `CDealInfo` / `CHistoryOrderInfo`.

## Senior rules

1. Server time windows; include slack after fills
2. Use deal `ENTRY_IN/OUT/INOUT/OUT_BY` correctly for PnL aggregation
3. After `DEAL_ADD` txs, history may need brief re-select
4. Filter magic/symbol/position identifier
5. Do not confuse history order tickets with live order tickets

## Sources

`historyselect.htm`, `historyselectbyposition.htm`, `dealproperties.htm`, `orderproperties.htm`, `cdealinfo.htm`, book 6.4.30–6.4.32
