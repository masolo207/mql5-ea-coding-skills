---
name: trade-permission-guards
description: >-
  Implement the full automated-trading permission stack: terminal AutoTrading,
  ACCOUNT_TRADE_ALLOWED/EXPERT, symbol trade mode, program rights, and IsStopped
  cooperative cancels.
---

# Trade permission guards

## Why seniors care

Most “broker random rejects” are missing permission/session preflights. Reference section **Trade Permission** mandates programmatic checks for unattended EAs.

## Minimum gate (before entries)

```text
TerminalInfoInteger(TERMINAL_TRADE_ALLOWED)        // terminal AutoTrading
TerminalInfoInteger(TERMINAL_CONNECTED)            // connectivity
AccountInfoInteger(ACCOUNT_TRADE_ALLOWED)          // account may trade
AccountInfoInteger(ACCOUNT_TRADE_EXPERT)           // experts allowed on account
MQLInfoInteger(MQL_TRADE_ALLOWED)                  // this program allowed to trade
symbol trade mode / sessions / sessions trade      // symbol-level
```

Then run symbol constraints (filling, stops, volume) and `OrderCheck`.

## Cooperative cancel

Long waits (history sync, retries) must poll `IsStopped()` and exit cleanly.

## Map failures to retcodes

Client/server AT disables → `CLIENT_DISABLES_AT` / `SERVER_DISABLES_AT`. Symbol rules → `LONG_ONLY` / `SHORT_ONLY` / `CLOSE_ONLY`.

## Sources

`tradepermission.htm`, `check.htm`, `terminalstatus.htm`, `accountinformation.htm`, `enum_trade_return_codes.htm`
