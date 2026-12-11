# Research map (v3)

Primary references: MetaQuotes [AlgoBook](https://www.mql5.com/en/book), [MQL5 Reference](https://www.mql5.com/en/docs), and [MetaTrader Help](https://www.metatrader5.com/en/terminal/help). The PDF at https://www.mql5.com/files/book/mql5book.pdf could not be opened as a complete document during this revision; accessible online chapters and indexed PDF excerpts were used. This is a targeted research pass, not a claim of reading every page. Original guidance is synthesized rather than copying the manual. Quantitative methodology requires additional literature.

## strategy-source-fidelity
- https://www.mql5.com/en/book/automation/experts
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://www.mql5.com/en/docs/series/copyrates

## lookahead-bias-prevention
- https://www.mql5.com/en/docs/series/copyrates
- https://www.mql5.com/en/docs/series/copybuffer
- https://www.mql5.com/en/docs/series/ibarshift
- https://www.mql5.com/en/docs/series/barscalculated

## ea-unit-testing
- https://www.mql5.com/en/book/intro/errors_debug
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction

## backtest-overfitting-prevention
- https://www.mql5.com/en/book/automation/tester/tester_criterion
- https://www.mql5.com/en/book/automation/tester/tester_ontester
- https://escholarship.org/uc/item/4w1110bb
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551

## multi-strategy-portfolio
- https://www.mql5.com/en/book/automation/account/account_netting_hedge
- https://www.mql5.com/en/book/automation/experts/experts_order_deal_position
- https://www.mql5.com/en/book/automation/experts/experts_history_select
- https://www.mql5.com/en/docs/trading/ordercalcprofit

## broker-feed-compatibility
- https://www.mql5.com/en/docs/constants/environment_state/marketinfoconstants
- https://www.mql5.com/en/docs/trading/ordercalcprofit
- https://www.mql5.com/en/docs/trading/ordercalcmargin
- https://www.mql5.com/en/docs/series/copyrates

## broker-server-time-dst
- https://www.mql5.com/en/book/common/timing/timing_gmt
- https://www.mql5.com/en/book/automation/tester/tester_time
- https://www.mql5.com/en/docs/dateandtime/TimeCurrent
- https://www.mql5.com/en/docs/dateandtime/timetradeserver
- https://www.mql5.com/en/docs/marketinformation/symbolinfosessiontrade

## prop-firm-risk-management
- https://www.mql5.com/en/book/automation/experts/experts_history_select
- https://www.mql5.com/en/docs/trading/ordercalcprofit
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction
- https://ftmo.com/en/trading-objectives/

## walk-forward-validation
- https://www.mql5.com/en/book/automation/tester
- https://www.metatrader5.com/en/terminal/help/algotrading/strategy_optimization
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://escholarship.org/uc/item/4w1110bb

## ea-performance-profiling
- https://www.metatrader5.com/en/metaeditor/help/development/profiling
- https://www.mql5.com/en/docs/common/getmicrosecondcount
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction

## tick-level-signal-detection
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/docs/series/copyticks
- https://www.mql5.com/en/book/automation/tester/tester_ticks

## backtest-live-parity
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/book/advanced/calendar
- https://www.mql5.com/en/book/automation/tester/tester_time
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction

## ea-code-audit
- https://www.mql5.com/en/book/automation/experts
- https://www.mql5.com/en/docs/series/copybuffer
- https://www.mql5.com/en/docs/event_handlers/ontradetransaction
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/book/intro/errors_debug

## minimal-implementation
- https://www.mql5.com/en/book/intro/errors_debug
- https://www.mql5.com/en/book/automation/experts
- https://www.mql5.com/en/docs/runtime/testing

## Native ML extension (v4)
See [native ML source review](native-ml-source-review.md) for source roles and limits.

### native-ml-mql5
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/book/common/matrices/matrices_ml
- https://www.mql5.com/en/code/1146
- https://www.mql5.com/en/docs/onnx/onnx_intro

### ml-rolling-window-training
- https://www.mql5.com/en/docs/series/copyrates
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/articles/23172
- https://www.mql5.com/en/articles/24161

### ml-feature-engineering
- https://www.mql5.com/en/docs/series/copyrates
- https://www.mql5.com/en/docs/series/copybuffer
- https://www.mql5.com/en/docs/series/ibarshift
- https://www.mql5.com/en/articles/21319
- https://www.mql5.com/en/articles/23703

### ml-trade-labeling
- https://www.mql5.com/en/articles/18864
- https://www.mql5.com/en/docs/series/copyticksrange
- https://www.mql5.com/en/docs/trading/ordercalcprofit
- https://www.mql5.com/en/book/automation/tester/tester_ticks

### ml-knn-pattern-matching
- https://www.mql5.com/en/articles/11678
- https://www.mql5.com/en/articles/21319
- https://www.mql5.com/en/code/1146
- https://www.mql5.com/en/articles/21514

### ml-logistic-regression
- https://www.mql5.com/en/articles/24146
- https://www.mql5.com/en/articles/23700
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning/matrix_lossgradient

### ml-ridge-regression
- https://www.mql5.com/en/docs/matrix/matrix_solves
- https://www.mql5.com/en/docs/matrix/matrix_solves/matrix_lstsq
- https://www.mql5.com/en/articles/11735
- https://www.mql5.com/en/book/common/matrices

### ml-decision-forest
- https://www.mql5.com/en/code/1146
- https://www.mql5.com/en/articles/23703
- https://www.mql5.com/en/articles/24161
- https://www.mql5.com/en/docs/runtime/testing

### ml-neural-network-training
- https://www.mql5.com/en/neurobook/index
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning/matrix_lossgradient
- https://www.mql5.com/en/articles/23172

### ml-regime-detection
- https://www.mql5.com/en/articles/11615
- https://www.mql5.com/en/articles/23703
- https://www.mql5.com/en/articles/24161
- https://www.mql5.com/en/code/1146

### ml-model-validation
- https://www.mql5.com/en/docs/matrix/matrix_machine_learning
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://escholarship.org/uc/item/4w1110bb
- https://www.mql5.com/en/articles/23700

### ml-model-drift-retraining
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11220237/
- https://doi.org/10.1145/2523813
- https://www.mql5.com/en/articles/23700
- https://www.mql5.com/en/articles/24161
- https://www.mql5.com/en/docs/runtime/testing

### ml-strategy-tester-integration
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/book/automation/tester/tester_time
