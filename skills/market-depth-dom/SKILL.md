---
name: market-depth-dom
description: >-
  Subscribe to Market Book (DOM), handle book events, and consume depth snapshots
  for pricing/execution logic. Use for DOM-aware entries, liquidity checks, or
  microstructure features.
---

# Market depth (DOM)

## Lifecycle

```text
MarketBookAdd(symbol)
→ handle book events / MarketBookGet snapshots
→ MarketBookRelease(symbol) on shutdown
```

## Rules

1. Confirm symbol supports depth
2. Treat DOM as event-driven and transient; copy snapshots before processing
3. Expect limited/no DOM realism in many tester modes — feature-flag DOM strategies
4. Release subscriptions to avoid leaks when symbols rotate

## Book sources

`6_2_marketbook.htm`, `6_2_1_marketbook_add_release.htm`–`6_2_4_marketbook_application.htm`, `6_1_22_symbols_market_depth.htm`
