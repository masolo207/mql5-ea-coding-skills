---
name: socket-tls-networking
description: >-
  Use MQL5 Socket* and SocketTls* APIs for persistent TCP/TLS connections when
  WebRequest is insufficient. Use for custom protocols, streaming feeds, or
  non-HTTP services from EAs.
---

# Socket & TLS networking

## When to use

- Persistent connections / non-HTTP protocols
- Streaming market or signal feeds
- Custom auth handshakes beyond simple HTTP

Otherwise prefer `WebRequest` (`webrequest-network-ea`).

## Lifecycle

```text
SocketCreate → SocketConnect → (SocketTlsHandshake) → Read/Send loops → SocketClose
```

Check `SocketIsConnected` / `SocketIsReadable` / `SocketIsWritable`; set `SocketTimeouts`. TLS: `SocketTlsCertificate`, `SocketTlsRead`/`ReadAvailable`/`Send`.

## Senior rules

1. Never block forever in `OnTick`; drive sockets from timer / state machine
2. Handle partial reads; buffer until framed messages complete
3. Permission/security: terminal may restrict; degrade gracefully
4. Tester: usually stub—replay from files/DB

## Sources

`network.htm`, `socketcreate.htm`, `socketconnect.htm`, `sockettlshandshake.htm`, `sockettlsread.htm`, book 7.5.5–7.5.10
