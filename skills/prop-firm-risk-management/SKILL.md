---
name: prop-firm-risk-management
description: "Use when adding explicit prop-firm risk rules, account-wide loss ceilings, daily reset policies, consistency monitoring or funding-program constraints to an EA."
license: MIT
---

# Rule-driven account risk

## Rule contract
Obtain current official terms for exact firm, program, phase, account and effective date. Encode separate functions for daily and total limits, static/trailing baseline, equity/balance reference, realized and unrealized P/L, swap/commission, reset timezone, drawdown ratchet, payout adjustment, news/weekend and consistency rules only if applicable. Never copy a percentage or reset schedule from another program. Unknown rules remain unresolved; do not hardcode defaults that could permit a breach.

## Engineering
- Compute account-wide equity against the applicable floor (not merely EA magic P/L). Avoid double-counting costs already included in equity or history. Use DEAL_ENTRY types, commission/fee/swap and balance operations according to rule; reconcile with provider's dashboard using known sample days.
- Snapshot baseline and day key at mandated boundary; persist or reconstruct from trusted history. For missed reset or untrustworthy baseline disable NEW exposure and alert until reconciled; do not silently initialize from current balance. A trailing floor may ratchet on balance, equity or end-of-day snapshot; implement exact definition.
- Before a trade calculate stressed incremental loss and projected margin using side, stop, spread, fees and slippage assumptions; account for pending exposure and other positions. OrderCalcProfit estimates planned price change only, not guaranteed maximum loss. Reserve capacity centrally or prevent cross-chart races. On every relevant quote/transaction and periodic heartbeat re-evaluate risk, not only new signal bars.
- Specify response at warning, block and breach: prohibit new risk, cancel owned pendings if authorized, allow risk-reducing closes; do not close manual/other-EA positions without explicit authorization. A local guard cannot guarantee compliance through disconnects, gaps, slippage or broker outages.

## Tests
Open floating loss at reset; commission posts after fill; weekend gap; trailing floor ratchet and payout; partial close; multi-symbol manual trade; simultaneous orders; restart mid-day and lost persistence; dashboard reconciliation. Verify exact equality boundary against actual rule wording.

## Acceptance
Versioned official rule table, numeric examples, account scope, risk state transitions and tested reset/recovery; report residual execution risk. Never market as guaranteed challenge pass.

## Primary references
- https://www.mql5.com/en/book/automation/experts/experts_history_select
- https://www.mql5.com/en/docs/trading/ordercalcprofit
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction
- https://ftmo.com/en/trading-objectives/

## Adversarial check
Scenario: A daily loss guard counts only closed EA trades and resets at broker midnight.

Required response: Use exact provider's equity and reset rules, include account-wide floating losses/costs, reconstruct baseline and block new exposure if unknown.
