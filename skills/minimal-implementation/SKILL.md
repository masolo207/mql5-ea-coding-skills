---
name: minimal-implementation
description: "Use when editing existing MQL5 EAs, implementing a focused fix or refactor, removing complexity, or when user requests no extra features, indicators or dependencies."
license: MIT
---

# Minimal, behavior-preserving changes

## Contract first
Identify requested behavior and non-goals; inspect existing code and baseline tests before editing. Explicitly separate semantic change (user-approved strategy/risk behavior) from implementation change (same externally observable behavior). Preserve inputs, defaults, units, magic numbers, order comments relied upon by tools, state format, file interfaces, supported account modes and original trade rules unless change requires a migration. Do not add compatibility fallbacks that alter trading behavior without disclosure.

## Patch rules
- Fix root cause in the narrowest owner (signal, execution, data, risk or state), not every similar-looking function. Reuse existing helpers and standard APIs. Introduce abstraction only if it reduces actual duplication or establishes a test seam; no speculative interfaces, extra indicators, filters, services, timers, database, network, or telemetry dependencies.
- For fixed-lot user requests do not replace sizing with risk percentage. For broker opens do not introduce timezone APIs. For performance requests do not change strategy timing or tester model to obtain speed.
- If a requested action necessarily affects another module, identify the dependency and make the smallest consistent change. If a safety/execution defect is outside scope, report it separately; don't silently remove guards or broaden authorization.
- Remove unreachable code only with evidence of no references/side effects; don't reformat unrelated code. Keep diff reviewable. If new input is indispensable, define units/default/migration and test legacy settings. If a rule is ambiguous, mark it rather than inventing additional filters.

## Regression contract
Capture baseline (compile, fixture, signals or trade trace), write failing case for defect, patch and rerun. In refactor mode require baseline semantic parity; in fix mode enumerate intended differences and check unaffected cases. Use code review focused on altered behavior; report tests actually run and environment gaps.

## Acceptance
Short diff summary with requested outcome, affected files, intentionally preserved behaviors, assumptions, added/removed dependencies (ideally none), and verification evidence. No claims of original fidelity if source is incomplete.

## Primary references
- https://www.mql5.com/en/book/intro/errors_debug
- https://www.mql5.com/en/book/automation/experts
- https://www.mql5.com/en/docs/runtime/testing

## Adversarial check
Scenario: User requests only a fixed-lot bug fix; agent adds ATR sizing and a news filter.

Required response: Reject scope creep; correct volume validation, preserve lot defaults and strategy, test boundaries and list other issues separately.
