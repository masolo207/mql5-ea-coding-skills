# MQL5 EA skills (English) — senior collection

Skills for writing **`.mq5` Expert Advisors at senior/expert level**.

Built from:
- Book CHM: `*(local authoring path omitted in public repo)* (*MQL5 Programming for Traders*)
- Reference CHM: `*(local authoring path omitted in public repo)* (*MQL5 Reference*, ~4134 HTML topics)

TOC extracts:
- `*(local authoring path omitted in public repo)*
- `*(local authoring path omitted in public repo)*

## Skill index (31)

### Wave A — Trade core
| Skill | Notes |
|---|---|
| `trade-ordersend-lifecycle` | OrderSend ≠ filled; TRADE_ACTION_* |
| `order-deal-position-model` | Entity model |
| `execution-filling-partial-closes` | FOK/IOC/RETURN, partials |
| `hedging-vs-netting` | + LIMIT_POSITIONS / HEDGE_PROHIBITED |
| `ontradetransaction-async` | Full tx type machine |
| `trade-error-handling-requotes` | Full trade retcode policy |
| `trade-permission-guards` | **New** — AT/account/program gates |
| `pending-orders-modify-expire` | Pendings lifecycle |
| `position-sltp-trailing` | SL/TP/trailing |
| `history-deals-orders` | HistorySelect* |

### Wave B — Data & signals
| Skill | Notes |
|---|---|
| `icustom-copybuffer-sync` | Handle sync + indexing |
| `multi-timeframe-indicators` | HTF alignment |
| `multi-symbol-ea` | Portfolio EAs |
| `timeseries-ticks-copy` | HCC/HC sync loading |
| `market-depth-dom` | DOM |

### Wave C — Runtime / tester
| Skill | Notes |
|---|---|
| `ea-events-timers-lifecycle` | Events + timers |
| `mql5-program-threading-model` | **New** — thread architecture |
| `tester-constraints-optimization` | Tester limits/modes |
| `optimization-frames-api` | **New** — frames/master-slave |

### Wave D — Architecture & StdLib
| Skill | Notes |
|---|---|
| `oop-ea-architecture` | Modular OOP |
| `ctrade-standard-library` | **New** — CTrade et al. |
| `cexpert-strategy-modules` | **New** — CExpert modules |

### Wave E — Integrations
| Skill | Notes |
|---|---|
| `webrequest-network-ea` | HTTP |
| `socket-tls-networking` | **New** — Socket/TLS |
| `sqlite-ea-persistence` | Database* API |
| `economic-calendar-news-ea` | News + cache |
| `onnx-ml-in-ea` | **New** — ONNX |
| `dll-ex5-libraries` | DLL/EX5 |
| `chart-objects-ea-ui` | Objects UI |
| `chart-events-custom-ipc` | Chart IPC |
| `symbol-sessions-margin-tradeperm` | Symbol preflight |

## Suggested study order (senior path)

1. `mql5-program-threading-model`
2. `trade-permission-guards`
3. `trade-ordersend-lifecycle` → `trade-error-handling-requotes` → `ontradetransaction-async`
4. `order-deal-position-model` → `hedging-vs-netting` → `execution-filling-partial-closes`
5. `ctrade-standard-library` (after raw understanding)
6. `icustom-copybuffer-sync` → `timeseries-ticks-copy` → `multi-timeframe-indicators`
7. `tester-constraints-optimization` → `optimization-frames-api`
8. Then architecture (`oop-ea-architecture`, optional `cexpert-strategy-modules`) and integrations

## Changelog

- **v1:** 24 book-derived skills
- **v2:** Deep reference pass on `mql5.chm` — upgraded core skills; added 7 skills: `ctrade-standard-library`, `cexpert-strategy-modules`, `trade-permission-guards`, `onnx-ml-in-ea`, `socket-tls-networking`, `optimization-frames-api`, `mql5-program-threading-model`

Proposal (DE): [`../docs/mql5-skill-set-proposal.md`](../docs/mql5-skill-set-proposal.md)
