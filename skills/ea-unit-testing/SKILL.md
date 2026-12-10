---
name: ea-unit-testing
description: "Use when writing tests for MQL5 Expert Advisors, fixing regressions, validating signals, order state transitions or verifying an EA before release."
license: MIT
---

# Executable tests and evidence

## Test layers
1. Extract pure predicates and transitions into narrow functions or .mqh code only when necessary. Keep production and test logic shared; pass market snapshots, clock and state explicitly. Do not copy the same rule into Python and claim production MQL was tested.
2. Native MQL5 script harness includes the production .mqh, feeds deterministic fixtures and counts assertions. Print expected/actual and unique case ID on failure; log a machine-readable final summary. Native compile: record MetaEditor build, compiler log, path and fresh EX5 artifact. Zero errors and investigate warnings; no claims based on process exit alone.
3. For platform-dependent behavior use Strategy Tester with fixed symbol, period, build, input set, data source, tick mode, deposit, leverage and cost assumptions. Use known cases and capture actual trade transactions. Test hedging/netting as supported.
4. Host-language models or adapters can test algebra and algorithms only; explicitly state which production code is executed and what MT5 semantics are stubbed. Never label them native compilation or full integration.
5. Use deterministic inputs, no network in unit tests. Test failure first for bugs; preserve an observed failing trace; patch; rerun the same case plus regressions.

## Minimal native harness pattern
```mql5
int failures=0;
void Check(const bool ok,const string id)
{
   if(!ok){ failures++; Print("FAIL ",id); }
}
void OnStart()
{
   Check(2+2==4,"harness-sanity"); // replace with production function calls
   PrintFormat("TEST_SUMMARY failures=%d",failures);
}
```
A script has no portable test-runner exit status; parse the explicit summary, require expected case count, fail missing/truncated logs. A real suite must call the actual production functions.

## Required edge cases
Exact threshold/tick-size boundary; long/short; data missing; new bar; repeated tick; restart with open position; rejected/partial order; timeout with eventual fill; netting collision; spread spike; zero trades and end of dataset. Select only applicable cases and mark N/A with rationale.

## Acceptance
Return test ID, expected/actual, result and evidence path; distinguish NOT RUN, FAIL, PASS. Never fake compilation, backtest or broker execution.

## Primary references
- https://www.mql5.com/en/book/intro/errors_debug
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction

## Adversarial check
Scenario: A C++ adapter passes 90 checks; MetaEditor is unavailable.

Required response: Report adapter tests only, native compilation and integration NOT RUN; provide reproducible native harness procedure.
