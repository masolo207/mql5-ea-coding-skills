# MQL5 EA Coding Skills

A focused collection of **Cursor Agent skills** for writing **MetaTrader 5 Expert Advisors (`.mq5`) at senior / expert level**.

These skills are **not** language basics (types, loops, `if`). They cover the hard parts of real EA work: trade request lifecycle, retcodes, hedging vs netting, async transactions, indicator sync, tester constraints, Standard Library trade classes, ONNX, networking, and more.

## Contents

| Path | What |
|---|---|
| [`skills/`](./skills/) | 31 Cursor skills (`*/SKILL.md`) |
| [`docs/mql5-skill-set-proposal.md`](./docs/mql5-skill-set-proposal.md) | Original skill-set proposal (DE) |
| [`docs/mql5-reference-skill-upgrade.md`](./docs/mql5-reference-skill-upgrade.md) | Reference-CHM upgrade notes (DE) |
| [`docs/source-map.json`](./docs/source-map.json) | High-level map of book/reference sections used |

## Skill list (31)

See [`skills/README.md`](./skills/README.md) for waves, study order, and changelog.

### Trade core
- `trade-ordersend-lifecycle` · `order-deal-position-model` · `execution-filling-partial-closes`
- `hedging-vs-netting` · `ontradetransaction-async` · `trade-error-handling-requotes`
- `trade-permission-guards` · `pending-orders-modify-expire` · `position-sltp-trailing` · `history-deals-orders`

### Data & signals
- `icustom-copybuffer-sync` · `multi-timeframe-indicators` · `multi-symbol-ea`
- `timeseries-ticks-copy` · `market-depth-dom`

### Runtime / tester
- `ea-events-timers-lifecycle` · `mql5-program-threading-model`
- `tester-constraints-optimization` · `optimization-frames-api`

### Architecture & Standard Library
- `oop-ea-architecture` · `ctrade-standard-library` · `cexpert-strategy-modules`

### Integrations
- `webrequest-network-ea` · `socket-tls-networking` · `sqlite-ea-persistence`
- `economic-calendar-news-ea` · `onnx-ml-in-ea` · `dll-ex5-libraries`
- `chart-objects-ea-ui` · `chart-events-custom-ipc` · `symbol-sessions-margin-tradeperm`

## How to use with Cursor

1. Copy one or more folders from `skills/<name>/` into your Cursor skills location (project or user skills), **or** point your agent at this repo.
2. Each `SKILL.md` has YAML `name` + `description` so agents can select them when relevant.
3. Prefer the **senior study order** in `skills/README.md` when teaching an agent a full EA stack.

## Sources & attribution

Skills were authored using:

- *MQL5 Programming for Traders* (book CHM / [mql5.com/en/book](https://www.mql5.com/en/book))
- *MQL5 Reference* (reference CHM / [mql5.com/en/docs](https://www.mql5.com/en/docs))

**This repository does not redistribute MetaQuotes CHM/HTML help files.** Skills cite chapter/HTML names and public URLs; wording is original guidance for agents.

## License

Skill text and docs in this repository: [MIT](./LICENSE).

MetaQuotes, MetaTrader, and MQL5 are trademarks of their respective owners. Refer to MetaQuotes documentation under their terms.

## Disclaimer

Trading involves risk. These materials are for software-engineering assistance only—not financial advice.
