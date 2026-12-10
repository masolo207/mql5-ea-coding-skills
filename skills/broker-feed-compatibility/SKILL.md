---
name: broker-feed-compatibility
description: "Use when an EA behaves differently across brokers, symbols or account types, when porting XAUUSD/forex/CFD/futures EAs, or diagnosing spread and price precision issues."
license: MIT
---

# Feed, contract and execution parity

## Reproduce before changing
Capture broker/server, terminal build, exact symbol, account currency, leverage/margin mode, symbol contract size, digits, point, tick size, tick values profit/loss, min/max/step/limit volume, execution/filling flags, stops/freeze levels, quote/trade sessions, spread distribution, commission/swap and tick-history coverage. Redact account identifiers. Freeze same code and settings; do not assume two suffix variants are identical instruments.

## Implementation contracts
- Distinguish points, pips, quote-currency price distance and account-currency risk. Convert once using properties of the traded symbol, not _Point/_Digits when another symbol is traded. Normalize price to SYMBOL_TRADE_TICK_SIZE (not merely digits); use directional rounding for protective stops, revalidate actual side and stops level, then OrderCheck. Do not silently increase risk to satisfy minimum stops.
- Validate fixed lot against step, min/max and directional volume limit. Reject invalid fixed lot or use explicitly approved rounding; never silently increase it. Use OrderCalcProfit/Margin as symbol/account-aware estimates, not universal contract-size formulas.
- Use bid/ask correctly: buy entry ask, sell entry bid; closing side reversed. Signals follow the original quote basis (chart mode may be bid or last). Trade execution mode and order type determine legal filling; RETURN is not allowed for market execution market orders.
- Preserve native D1/W1/MN1 if required; do not replace broker bars with UTC sessions. Compare bar opens and actual ticks after normalizing timestamps with known offset history.

## Diagnostic order
1. Data completeness/clock/first mismatched signal snapshot.
2. Signal inputs, spread, rounding and scheduling.
3. Order request and check/result retcodes.
4. Fill price, volume, latency, costs and exit triggers.
5. Aggregate statistics only after explaining first causal divergence.
Run a controlled same-feed comparison before attributing differences to execution. Different brokers are not independent market samples.

## Acceptance
Provide symbol-spec diff, matched data window, earliest divergent trace, classification (feed vs logic vs execution vs unknown), and targeted correction or evidence that difference is intrinsic.

## Primary references
- https://www.mql5.com/en/docs/constants/environment_state/marketinfoconstants
- https://www.mql5.com/en/docs/trading/ordercalcprofit
- https://www.mql5.com/en/docs/trading/ordercalcmargin
- https://www.mql5.com/en/docs/series/copyrates

## Adversarial check
Scenario: A 300-point stop on a two-digit gold feed and a three-digit feed is assumed equal.

Required response: Show different quote distances, preserve intended units, use traded-symbol tick grid and compare first divergence.
