---
name: ml-strategy-tester-integration
description: "Integrate self-training MQL5 models into Strategy Tester and optimization without future data, cross-pass contamination or event-timing changes."
license: MIT
---

# Native ML in Strategy Tester

## Execution contract
Freeze terminal build, exact symbol/feed, timeframe, test dates, warm-up, tick mode, starting capital, leverage, costs, execution delay, input set, seed and training policy. Model fits inside EA from data available at simulated decision time; no files trained on later history. Tester clock is simulated; do not use wall clock for decisions or random seed. Initial training can use pre-start history only up to the test decision cutoff; verify available data and warm-up exclusion. If insufficient, wait or apply documented fallback. For historical candidate replay cap CopyRates/CopyTicksRange by simulated cutoff and validate availability; do not trust a file containing future rows merely because it is local.
## Event and resource budget
Use closed-bar stable identity independent of chart timeframe; on new eligible bar resolve matured labels, evict, fit if due and predict with immutable model. OnTick/OnTimer share program event queue; timer is not a background worker. Keep risk/position management responsive. Use bounded chunks or schedule fitting; do not place a trade at historical signal price after training delay. Define simulated compute-latency limitations (tester wall-clock compute may not advance market time like live); stress entry delays and actual live profiling separately. Real ticks preferred for intrabar barriers/trailing; report missing/generated fallback and distinguish from modeled modes. Coarse modes only if semantics allow; no equivalence claim without trace.
## Optimization and isolation
MQLInfoInteger(MQL_TESTER/MQL_OPTIMIZATION/MQL_FORWARD) gates cosmetic logging only; no silent change of learning/entry logic. Use agent-local file sandbox; no FILE_COMMON shared mutable model state. Avoid persisted weights during optimization; rebuild from deterministic data/seed each pass. If input files needed ship via verified tester_file rules and immutable dataset with availability filtering; no Python, network or DLL requirement for native implementation. Check terminal-specific APIs/build; record actual compiler evidence.
OnTester custom score finite and predefined; reject invalid/low-support passes with dominated finite score. Separate fit hyperparameters from strategy/risk and evaluation threshold; optimize on development only. Built-in forward is a split, not repeated walk-forward. Preserve all trials/seed/config, use frames if required, report wall time, fit counts, peak samples and baseline. Do not choose best seed using holdout. Repeat same settings and compare signal/model/label/intent traces (hashes or stable numeric tolerance declared).
## Trace and performance fixture
Use logical keys (symbol, TF, signal bar, model version, sample ID). At every fit record oldest eligible bar, latest label availability, row count, seed, schema and fit outcome; at prediction record original score and gate reason; at maturity record target and original prediction. In parallel tests compare two pass traces with identical policy and seed; do not write model state under a common fixed filename. Record warm-up readiness and fit duration via monotonic profiling only, never use wall time as simulated signal input. A native script fixture tests arithmetic; actual tester passes test event scheduling and broker semantics separately.

## Tests and acceptance
Run ML_DISABLED vs original trace; OBSERVE vs disabled; two identical deterministic passes; alternate seed sensitivity; different chart TF with same working TF; no future data (prefix invariance); parallel pass isolation; warm-up shortage, failed retrain, missing ticks, delay, restart and partial fills; compare actual native logs. For real/live comparison capture first divergence in data, model version, prediction, gate or fill. Native compilation/integration NOT RUN if environment absent; no invented tester statistics.

## Primary references
- https://www.mql5.com/en/docs/runtime/testing
- https://www.mql5.com/en/book/automation/tester/tester_ticks
- https://www.mql5.com/en/docs/event_handlers/ontick
- https://www.mql5.com/en/book/automation/tester/tester_time

## Adversarial check
Scenario: Two optimization agents load/update the same FILE_COMMON model, and a backtest starts with weights learned on the entire history.

Required response: Isolate or rebuild per pass, prohibit future snapshots, freeze causal policy and compare reproducible traces and baseline behavior.
