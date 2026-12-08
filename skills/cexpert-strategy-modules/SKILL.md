---
name: cexpert-strategy-modules
description: >-
  Build or extend CExpert-based strategies with signal, money, trailing, and trade
  modules (Include\Expert). Use for Wizard-style modular EAs or custom subclasses.
---

# CExpert strategy modules

## Idea

`CExpert` (`#include <Expert/Expert.mqh>`) is a base trading strategy engine with virtual hooks and pluggable:
- trading **signal** module
- **money** management module
- **trailing** module
- **trade** object (`CExpertTrade` / `CTrade` lineage)

Workflow: design algorithm → subclass `CExpert` → override virtuals → `InitSignal/Money/Trailing/Trade` → `InitIndicators` → event processing flags.

## Identity

Positions belong to the EA via **symbol + magic**. On hedging accounts magic is critical because multiple positions per symbol exist.

## Senior guidance

1. Keep overrides small; push indicators into `InitIndicators`
2. `ValidationSettings` must fail closed on bad inputs
3. Respect `MaxOrders` and hedge/netting assumptions
4. Enable only needed processors: `OnTickProcess`, `OnTradeProcess`, `OnTimerProcess`
5. If the architecture fights you, drop to custom OOP (`oop-ea-architecture`) + `ctrade-standard-library` instead of forcing Wizard patterns

## Sources

`cexpert.htm`, `expertclasses.htm`, Standard Library Strategy Modules section, book wizard chapters where relevant
