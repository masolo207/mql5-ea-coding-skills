---
name: webrequest-network-ea
description: >-
  Integrate WebRequest (both overloads) and know when to escalate to Socket/TLS.
  Use for HTTP APIs from EAs with allowlists, timeouts, and tester stubs.
---

# WebRequest networking (senior)

## Two WebRequest overloads

1. Form-style `key=value` (+ cookie/referer helpers)
2. Custom headers + body for REST/JSON APIs (`headers` separated by `\r\n`)

Both need URL permission in Terminal settings (`Allow WebRequest`).

## Senior rules

- Timeout mandatory; treat as slow I/O off the hot tick path (timer/new-bar)
- Parse HTTP status from result headers/body defensively
- Gate with `TerminalInfoInteger` permission-related checks where applicable
- In tester/optimization: cache replay (`tester_file` / SQLite), do not assume live HTTP
- Escalation path: raw `Socket*` + TLS for non-HTTP or persistent connections → `socket-tls-networking`

## Sources

`webrequest.htm`, `network.htm`, `allow_net_request` docs in reference, book 7.5.4, `testing.htm`
