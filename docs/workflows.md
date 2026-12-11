# Choose the minimum skills for the job

Load the starting skills, then domain skills only for mechanisms actually touched. No all-skills prompt.

| Task | Start with | Add when needed |
|---|---|---|
| Audit existing EA | ea-code-audit | relevant trade/data skills; no edits by default |
| Bug fix / refactor | minimal-implementation, ea-unit-testing | ea-code-audit and affected subsystem |
| Slow tester / live handler | ea-performance-profiling, minimal-implementation | timeseries-ticks-copy, ea-events-timers-lifecycle |
| Broker result mismatch | broker-feed-compatibility, backtest-live-parity | broker-server-time-dst, trade-error-handling-requotes |
| New trading idea or strategy port | strategy-source-fidelity, lookahead-bias-prevention, ea-unit-testing | trade-ordersend-lifecycle and actual required mechanics |
| Optimize input settings | backtest-overfitting-prevention, walk-forward-validation | tester-constraints-optimization, optimization-frames-api |
| Multi-strategy EA | multi-strategy-portfolio, hedging-vs-netting | order-deal-position-model, ontradetransaction-async |
| Tick-level EA | tick-level-signal-detection, lookahead-bias-prevention | timeseries-ticks-copy, trade-ordersend-lifecycle |
| Prop-firm safeguards | prop-firm-risk-management, broker-server-time-dst | history-deals-orders and ownership/execution skills |

| Native self-training EA | native-ml-mql5, ml-rolling-window-training, ml-feature-engineering, ml-trade-labeling | choose one learner, ml-model-validation, ml-strategy-tester-integration |
| KNN historical pattern match | ml-knn-pattern-matching, ml-feature-engineering | ml-trade-labeling, ml-rolling-window-training |
| Online trade-quality filter | ml-logistic-regression, ml-trade-labeling, ml-model-validation | ml-model-drift-retraining, history-deals-orders |
| Adaptive regime EA | ml-regime-detection, ml-rolling-window-training | ml-decision-forest if supervised, ml-model-validation |

See [native ML workflows](native-ml-workflows.md) for exact routing, temporal contracts and evidence requirements.

## Required output by workflow
Audit: findings with file:line, evidence and reproduction. Fix: small diff, regression. Performance: measured hotspot, before/after and unchanged signal trace. Strategy: rule matrix and documented assumptions. Optimization: trial ledger, chronological validation and costs. Parity: first divergence, not just total profit.

## Example request
"Apply the EA audit and performance skills to my existing EA. Preserve trading logic and .set compatibility. First identify bottlenecks, then make the smallest measured improvements. Report actual test evidence and what cannot be verified."

Skills are instructions, not compiled EA dependencies. Users need only the skill folders for normal use; Python tools are optional development utilities.
