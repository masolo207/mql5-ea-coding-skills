---
name: oop-ea-architecture
description: >-
  Structure complex Expert Advisors with MQL5 classes/interfaces/composition
  (signal, risk, execution, state modules). Use when an EA grows beyond a single
  file procedural script or needs testable separation of concerns.
---

# OOP architecture for Expert Advisors

## Recommended module split

- **Signal** — indicator/timeseries inputs → desired side/strength
- **Risk** — sizing, limits, session/news filters
- **Execution** — OrderCheck/Send, modify, close; retcode policy
- **State** — positions/orders intent vs actual; recovery from history/transactions
- **Services** — logging, persistence, network

Use classes/interfaces for seams; prefer composition over deep inheritance.

## MQL5 OOP notes

- Abstract classes/interfaces for replaceable signal sources
- Virtual methods for execution backends (live vs dry-run)
- Careful with pointers/`new`/`delete` lifetimes across `OnDeinit`
- Templates only when they reduce duplication without obfuscating trade logic

## Agent rules

1. Keep `OnTick`/`OnTimer` thin: dispatch into modules
2. No direct `OrderSend` scattered across signal code
3. Encapsulate magic/symbol filters in one place

## Book sources

`3_2_classes_and_interfaces.htm`, `3_2_1_classes_abstraction.htm`–`3_2_5_classes_composition.htm`, `3_2_11_classes_inheritance.htm`, `3_2_14_classes_virtual_override.htm`, `3_2_18_classes_abstract_interfaces.htm`, `3_3_templates.htm`
