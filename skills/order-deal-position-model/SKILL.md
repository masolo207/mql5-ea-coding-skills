---
name: order-deal-position-model
description: >-
  Explain MQL5 order → deal → position semantics and the related list/get APIs.
  Use when an EA confuses tickets/identifiers, reconstructs state, or mixes
  pending orders with open positions.
---

# Order / deal / position model

## Model

- **Order** — request to the trade server (market or pending).
- **Deal** — executed trade fact produced when an order is filled (possibly multiple deals per order).
- **Position** — net (netting) or ticketed (hedging) open exposure after deals.

EAs break when they treat these IDs as interchangeable.

## API map

| Concern | Typical APIs |
|---|---|
| Open orders | `OrdersTotal`, `OrderSelect`, `OrderGet*` |
| Positions | `PositionsTotal`, `PositionSelect*`, `PositionGet*` |
| Deals / history orders | `HistorySelect*`, `HistoryDealGet*`, `HistoryOrderGet*` |

## Rules of thumb

1. A successful market buy may create: order → deal(s) → position (or update netting position).
2. Pending orders exist in the **order** list until triggered/canceled; they are not positions.
3. Store **magic + symbol (+ position identifier)** deliberately; do not assume ticket stability across close/reopen.
4. Hedging vs netting changes what “the position” means — use `hedging-vs-netting`.

## Agent checklist

- Name variables `order_ticket`, `deal_ticket`, `position_ticket` / `position_id` distinctly
- When logging fills, log deal properties, not only order tickets
- For strategy state, prefer position snapshots + transaction stream over single tickets

## Book sources

`6_4_2_experts_order_deal_position.htm`, `6_4_4_experts_order_type.htm`, `6_4_22_experts_order_list.htm`–`6_4_28_experts_positionget_funcs.htm`, `6_4_29_experts_deal_properties.htm`
