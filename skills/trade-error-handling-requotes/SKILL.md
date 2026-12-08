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

Always `ResetLastError` around non-trade calls when you need clean diagnostics. For trades, **retcode is authoritative**.

## Success-ish retcodes

- `TRADE_RETCODE_PLACED` (10008) — order placed
- `TRADE_RETCODE_DONE` (10009) — request completed
- `TRADE_RETCODE_DONE_PARTIAL` (10010) — partial completion → **reconcile volume**

## Transient → bounded retry (re-read prices, backoff, cap N)

- `REQUOTE` (10004), `PRICE_CHANGED` (10020), `PRICE_OFF` (10021)
- `TIMEOUT` (10012), `CONNECTION` (10031), `LOCKED` (10028)
- Sometimes `TOO_MANY_REQUESTS` (10024) → **slow down hard**, do not spin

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
elif transient: refresh tick → rebuild request → retry <= N
elif invalid_request_family: log fields → fix generator → no retry
elif permission/limit/fifo: disable entries → alert → flatten-only mode
else: reconcile portfolio before any resend (avoid duplicate exposure)
```

## Reference sources

`enum_trade_return_codes.htm`, `errorcodes.htm`, `getlasterror.htm`, `ordersend.htm`, `tradepermission.htm`
