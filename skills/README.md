# Skill catalog — 58 portable MQL5 agent skills

Start with [workflow routing](../docs/workflows.md). Existing paths are unchanged. Load only relevant skills.

## Engineering workflows (14)
- [strategy-source-fidelity](strategy-source-fidelity/SKILL.md) — Strategy contract and source fidelity
- [lookahead-bias-prevention](lookahead-bias-prevention/SKILL.md) — Causal data and temporal alignment
- [ea-unit-testing](ea-unit-testing/SKILL.md) — Executable tests and evidence
- [backtest-overfitting-prevention](backtest-overfitting-prevention/SKILL.md) — Multiple testing and robust selection
- [multi-strategy-portfolio](multi-strategy-portfolio/SKILL.md) — Independent signals and shared exposure
- [broker-feed-compatibility](broker-feed-compatibility/SKILL.md) — Feed, contract and execution parity
- [broker-server-time-dst](broker-server-time-dst/SKILL.md) — Clocks, sessions and historical offsets
- [prop-firm-risk-management](prop-firm-risk-management/SKILL.md) — Rule-driven account risk
- [walk-forward-validation](walk-forward-validation/SKILL.md) — Chronological validation and deployment simulation
- [ea-performance-profiling](ea-performance-profiling/SKILL.md) — Measure-first performance engineering
- [tick-level-signal-detection](tick-level-signal-detection/SKILL.md) — Tick stream and deterministic state machines
- [backtest-live-parity](backtest-live-parity/SKILL.md) — First-divergence diagnosis
- [ea-code-audit](ea-code-audit/SKILL.md) — Evidence-driven EA audit
- [minimal-implementation](minimal-implementation/SKILL.md) — Minimal, behavior-preserving changes

## Trade core (10)
- [trade-ordersend-lifecycle](trade-ordersend-lifecycle/SKILL.md)
- [order-deal-position-model](order-deal-position-model/SKILL.md)
- [execution-filling-partial-closes](execution-filling-partial-closes/SKILL.md)
- [hedging-vs-netting](hedging-vs-netting/SKILL.md)
- [ontradetransaction-async](ontradetransaction-async/SKILL.md)
- [trade-error-handling-requotes](trade-error-handling-requotes/SKILL.md)
- [trade-permission-guards](trade-permission-guards/SKILL.md)
- [pending-orders-modify-expire](pending-orders-modify-expire/SKILL.md)
- [position-sltp-trailing](position-sltp-trailing/SKILL.md)
- [history-deals-orders](history-deals-orders/SKILL.md)

## Data and signals (5)
- [icustom-copybuffer-sync](icustom-copybuffer-sync/SKILL.md)
- [multi-timeframe-indicators](multi-timeframe-indicators/SKILL.md)
- [multi-symbol-ea](multi-symbol-ea/SKILL.md)
- [timeseries-ticks-copy](timeseries-ticks-copy/SKILL.md)
- [market-depth-dom](market-depth-dom/SKILL.md)

## Runtime/tester (4)
- [ea-events-timers-lifecycle](ea-events-timers-lifecycle/SKILL.md)
- [mql5-program-threading-model](mql5-program-threading-model/SKILL.md)
- [tester-constraints-optimization](tester-constraints-optimization/SKILL.md)
- [optimization-frames-api](optimization-frames-api/SKILL.md)

## Architecture (3)
- [oop-ea-architecture](oop-ea-architecture/SKILL.md)
- [ctrade-standard-library](ctrade-standard-library/SKILL.md)
- [cexpert-strategy-modules](cexpert-strategy-modules/SKILL.md)

## Integrations (9)
- [webrequest-network-ea](webrequest-network-ea/SKILL.md)
- [socket-tls-networking](socket-tls-networking/SKILL.md)
- [sqlite-ea-persistence](sqlite-ea-persistence/SKILL.md)
- [economic-calendar-news-ea](economic-calendar-news-ea/SKILL.md)
- [onnx-ml-in-ea](onnx-ml-in-ea/SKILL.md)
- [dll-ex5-libraries](dll-ex5-libraries/SKILL.md)
- [chart-objects-ea-ui](chart-objects-ea-ui/SKILL.md)
- [chart-events-custom-ipc](chart-events-custom-ipc/SKILL.md)
- [symbol-sessions-margin-tradeperm](symbol-sessions-margin-tradeperm/SKILL.md)

v3 adds engineering workflows; v2 was the 31-skill technical reference collection. See [research map](../docs/research-map.md) and [implementation plan](../docs/implementation-plan.md).

## Native adaptive machine learning (13)
- [native-ml-mql5](native-ml-mql5/SKILL.md) — Native adaptive ML architecture
- [ml-rolling-window-training](ml-rolling-window-training/SKILL.md) — Rolling windows and delayed learning
- [ml-feature-engineering](ml-feature-engineering/SKILL.md) — Point-in-time features and preprocessing
- [ml-trade-labeling](ml-trade-labeling/SKILL.md) — Trade outcome and shadow labels
- [ml-knn-pattern-matching](ml-knn-pattern-matching/SKILL.md) — KNN and historical analogs
- [ml-logistic-regression](ml-logistic-regression/SKILL.md) — Logistic regression and online SGD
- [ml-ridge-regression](ml-ridge-regression/SKILL.md) — Ridge regression for continuous targets
- [ml-decision-forest](ml-decision-forest/SKILL.md) — Decision forests with ALGLIB
- [ml-neural-network-training](ml-neural-network-training/SKILL.md) — Native MLP training
- [ml-regime-detection](ml-regime-detection/SKILL.md) — Market regimes and clustering
- [ml-model-validation](ml-model-validation/SKILL.md) — Chronological model validation
- [ml-model-drift-retraining](ml-model-drift-retraining/SKILL.md) — Drift, lifecycle and recovery
- [ml-strategy-tester-integration](ml-strategy-tester-integration/SKILL.md) — Native ML in Strategy Tester

See [native ML workflows](../docs/native-ml-workflows.md) for targeted routing. These skills do not require ONNX, Python, DLLs or network access at runtime.
