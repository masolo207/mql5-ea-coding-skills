---
name: position-sltp-trailing
description: >-
  Modify position SL/TP, implement trailing stops, and pre-check margin/profit
  with OrderCalcMargin / OrderCalcProfit. Use when coding protective stops,
  breakeven, or trailing logic in Expert Advisors.
---

# Position SL/TP & trailing

## Modify stops

- Use position-modify trade requests to update SL/TP
- Validate against symbol stops level, freeze level, tick size, and current bid/ask side rules
- After modify, confirm via position properties and/or transactions — do not assume local SL state

## Trailing pattern

1. Read position open price, current price, current SL
2. Compute candidate SL with distance in points/price, normalized to tick size
3. Only move SL in favorable direction; optionally require step threshold to reduce spam modifies
4. Skip modifies inside freeze level / when trade context busy

## Pre-trade math

- `OrderCalcMargin` / `OrderCalcProfit` for sizing and expected outcomes
- Combine with account free margin checks before opening add-ons

## Book sources

`6_4_15_experts_modify_position.htm`, `6_4_16_experts_trailing_stop.htm`, `6_4_7_experts_ordercalcmargin.htm`, `6_4_8_experts_ordercalcprofit.htm`, `6_3_7_account_margin.htm`
