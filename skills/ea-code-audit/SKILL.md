---
name: ea-code-audit
description: "Use when reviewing, debugging or hardening an existing .mq5/.mqh Expert Advisor, finding logic bugs, or assessing code quality without unrequested strategy changes."
license: MIT
---

# Evidence-driven EA audit

## Scope and evidence
Read entry points, includes, inputs, event handlers, state and trade call graph. Inventory existing features, account assumptions and external dependencies. Freeze baseline and reproduce reported failure where possible. If source unavailable, don't claim audit of compiled EX5 internals. Audit is read-only unless user requests changes. Keep security/ownership/risk issues distinct from style and strategic speculation.

## Review checklist
- Signals: bar indexing, causal timestamps, exact copy counts, zero/EMPTY_VALUE, handle lifetime, data warmup, stale state, multi-symbol properties, setup invalidation and repeated signals.
- Execution: MqlTradeRequest initialization, legal action/filling, tick-grid/volume units, stops side/distance, account permissions, OrderCheck and server retcode. OrderSend true is not a fill; reconcile accepted, partial, timeout and restart. Detect blindly retried orders.
- State: distinguish order/deal/position IDs; symbol/magic/ticket ownership; netting incompatibilities; pending reservations; history selection and entry/exit semantics; no cross-chart race assumptions.
- Runtime: event coalescing, long transaction handlers, busy waits, API availability, blocking I/O, timer teardown and resource cleanup. Distinguish tester from live differences.
- Risks: unbounded lot escalation, incorrect units or SL/TP, risk controls operating on wrong scope, unsupported account assumptions. Do not redesign risk policy without authorization.
- Maintenance: dead code, unused parameters, duplicated rules, overly broad refactors, secret leakage and undeclared imports. Do not add frameworks or unrelated filters to fix a localized bug.

## Finding contract
Each item: ID, severity (critical=uncontrolled exposure/data leakage; high=wrong trades or invalid execution; medium=degradation; low=maintainability), file:line, observed evidence, mechanism, reproduction fixture, expected behavior, smallest fix and regression. Separate confirmed defects from hypotheses and intentional behavior; no severity inflation.

## Acceptance
Prioritized findings, coverage/limitations, native compile/test status, patch scope if authorized, regression evidence. Do not report "clean" if only static review was possible.

## Primary references
- https://www.mql5.com/en/book/automation/experts
- https://www.mql5.com/en/docs/series/copybuffer
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/book/intro/errors_debug

## Adversarial check
Scenario: User asks only to audit; agent rewrites execution and adds risk filters.

Required response: Return evidence-based findings without edits; distinguish bugs from optional improvements and provide smallest fix proposals.
