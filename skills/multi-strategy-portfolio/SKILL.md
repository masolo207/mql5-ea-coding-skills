---
name: multi-strategy-portfolio
description: "Use when combining independent EAs or strategies in one MQL5 EA, managing shared symbol exposure, magic numbers, correlated positions or portfolio accounting."
license: MIT
---

# Independent signals and shared exposure

## Design
Establish account mode using ACCOUNT_MARGIN_MODE before promising independent positions. On hedging accounts use symbol + module magic + ticket/position identifier, and reconcile orders/deals. On netting accounts same-symbol deals aggregate: separate SL/TP per module cannot exist natively. Choose explicit exclusive ownership, or a separately specified virtual ledger with reconciliation and aggregate execution; don't silently net conflicting strategies or modify another module's stop.

Separate each strategy's signal state, timeframe, level, sizing and exit rules. Use deterministic arbitration for simultaneous signals (priority, capacity, conflict policy) and record rejected intents. Do not reassign existing magic IDs or input names without migration. Magic uniqueness must cover all instances/symbols where relevant, not just modules in one chart. Position identifier is not order/deal ticket. Comments are diagnostics, not sole ownership keys.

## Shared controls
Compute projected gross/net symbol exposure, pending-order exposure and risk in account currency. Include manual trades when measuring account-wide limits; never close external positions without explicit authority. Use OrderCalcProfit for hypothetical stop loss and OrderCheck for actual request constraints. A local position counter is not an account-wide atomic reservation: multi-EA charts can race. Prefer one execution owner or explicit lock/reservation and recovery policy. Timeout remains unresolved until order/deal/position reconciliation. Partial fills count filled volume, not requested volume.

## Research and testing
Test modules standalone with frozen parameters, then combined with same data, normalized sizing, identical costs and portfolio constraints. Compare same-time equity/return series (including floating risk), pairwise correlation, co-loss and concurrent exposures; trade-index correlation is meaningless with asynchronous entries. Test simultaneous opposite signals, two modules same direction, manual position, restart, partial fill, shared max exposure, daily reset.

## Acceptance
Ownership/position model, arbitration and risk scope documented; module isolation demonstrated; portfolio trade attribution reconciles to actual deals; limitations on netting explicit; no arbitrary portfolio rules added to a strategy reproduction.

## Primary references
- https://www.mql5.com/en/book/automation/account/account_netting_hedge
- https://www.mql5.com/en/book/automation/experts/experts_order_deal_position
- https://www.mql5.com/en/book/automation/experts/experts_history_select
- https://www.mql5.com/en/docs/trading/ordercalcprofit

## Adversarial check
Scenario: Two strategies on a netting XAUUSD account each request their own SL/TP.

Required response: Explain one native net position; use exclusive ownership or explicitly designed virtual positions, not independent ticket stops.
