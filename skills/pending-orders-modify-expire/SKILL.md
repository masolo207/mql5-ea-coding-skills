---
name: pending-orders-modify-expire
description: >-
  Place, modify, delete, and expire pending orders with correct type_time /
  expiration and freeze-level awareness. Use when building limit/stop entry
  logic or pending lifecycle management in .mq5 EAs.
---

# Pending orders: place / modify / expire

## Essentials

- Pending placement uses trade request actions for pending order types
- Modification and deletion are separate request kinds — do not reuse market-send templates blindly
- Expiration: honor symbol expiration modes + request `type_time` / `expiration`
- Respect stop/freeze levels when placing or moving prices

## Agent rules

1. After place, track **order ticket** (not position)
2. Before modify/delete, re-select order and verify it still exists/pending
3. On trigger, expect transition into deals/positions via transaction handlers
4. Filter own pendings by magic+symbol; ignore foreign orders

## Book sources

`6_4_6_experts_pending_expiration.htm`, `6_4_19_experts_pending.htm`, `6_4_20_experts_modify_order.htm`, `6_4_21_experts_remove_order.htm`, `6_4_25_experts_order_filter.htm`, `6_1_17_symbols_expiration.htm`
