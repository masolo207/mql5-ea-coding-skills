---
name: trade-error-handling-requotes
description: >-
  Classify MQL5 trade server return codes vs GetLastError, with retry/abort/reconcile
  policies including FIFO, freeze, invalid fill, and position limits. Use for live-hardening
  Expert Advisors.
---

# Trade error handling & requotes (senior)

## Two error domains

| Domain | Source | Examples |
|---|---|---|
| MQL runtime | `GetLastError` / `_LastError` | bad handle, array OOB, file IO |
| Trade server | `MqlTradeResult.retcode` / check retcode | requote, no money, invalid stops |

Always `ResetLastError` around non-trade calls when you need clean diagnostics. For trades, inspect the boolean, runtime error, check/result retcode and actual server/account state; a return code is not proof of exposure.

## Success-ish retcodes

- `TRADE_RETCODE_PLACED` (10008) — order placed
- `TRADE_RETCODE_DONE` (10009) — request completed
- `TRADE_RETCODE_DONE_PARTIAL` (10010) — partial completion → **reconcile volume**

## Retry only after resolving the prior intent

- `REQUOTE` (10004), `PRICE_CHANGED` (10020), `PRICE_OFF` (10021): if the prior request is confirmed not executed, refresh quote, revalidate signal and constraints, and use bounded backoff.
- `TIMEOUT` (10012), `CONNECTION` (10031), `LOCKED` (10028), missing/ambiguous result: retain an unresolved intent; do not resend until reconciliation establishes its outcome. Reconcile active orders, deals and positions with symbol/magic and known identifiers. A timeout alone does not establish zero exposure at the client.
- `TOO_MANY_REQUESTS` (10024): throttle, reconcile, then retry only if safe. Never spin in an event handler.
- If reconciliation cannot establish outcome, block duplicate/new exposure for the affected intent and surface the unresolved state; never clear pending state solely on elapsed time.

## Hard abort / fix request (do not blind-retry)

- `INVALID`, `INVALID_VOLUME`, `INVALID_PRICE`, `INVALID_STOPS`, `INVALID_EXPIRATION`
- `INVALID_FILL` (10030) → recompute filling from symbol flags
- `TRADE_DISABLED`, `MARKET_CLOSED`, `NO_MONEY`
- `SERVER_DISABLES_AT` / `CLIENT_DISABLES_AT`
- `LONG_ONLY` / `SHORT_ONLY` / `CLOSE_ONLY` / `HEDGE_PROHIBITED`
- `FIFO_CLOSE` (10045) — account requires FIFO closes
- `LIMIT_ORDERS` / `LIMIT_VOLUME` / `LIMIT_POSITIONS`
- `FROZEN` (10029), `POSITION_CLOSED`, `CLOSE_ORDER_EXIST`, `INVALID_CLOSE_VOLUME`

## LIMIT_POSITIONS differs by accounting mode

- **Netting:** limit is on open positions; new orders that would increase position count are blocked; pendings may still be allowed in ways that cannot increase count
- **Hedging:** pendings count with positions because activation opens a new position

## Policy template

```text
retcode = result.retcode
if success_family: mark ACCEPTED → await/reconcile
elif confirmed_nonexecution and retryable and signal_still_valid: bounded retry
elif ambiguous: keep reservation → reconcile → no resend until resolved
elif invalid_request_family: log fields → fix generator → no retry
elif permission/limit/fifo: block affected entries → alert; no unauthorized flatten
else: reconcile portfolio before any resend (avoid duplicate exposure)
```

## Reference sources

`enum_trade_return_codes.htm`, `errorcodes.htm`, `getlasterror.htm`, `ordersend.htm`, `tradepermission.htm`

Primary references: https://www.mql5.com/en/docs/constants/errorswarnings/enum_trade_return_codes and https://www.mql5.com/en/docs/trading/ordersend . Regression: simulate timeout followed by a late fill; no second order may be issued while the first outcome is unknown.
