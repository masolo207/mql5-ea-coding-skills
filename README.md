# MQL5 EA Engineering Skills

**58 focused Agent Skills for developing, auditing, debugging, optimizing and validating MetaTrader 5 Expert Advisors.** For existing EAs as well as new trading ideas. Not a trading strategy collection, runtime library, or promise of profitability.

## Start here

| Your task | Start with |
|---|---|
| Audit an existing EA | [EA code audit](skills/ea-code-audit/SKILL.md) |
| Fix a bug without changing strategy | [Minimal implementation](skills/minimal-implementation/SKILL.md), [unit testing](skills/ea-unit-testing/SKILL.md) |
| Speed up tester or live execution | [Performance profiling](skills/ea-performance-profiling/SKILL.md) |
| Different broker results | [Broker compatibility](skills/broker-feed-compatibility/SKILL.md), [live parity](skills/backtest-live-parity/SKILL.md) |
| Implement a trading idea faithfully | [Strategy fidelity](skills/strategy-source-fidelity/SKILL.md), [causality](skills/lookahead-bias-prevention/SKILL.md) |
| Build a self-training EA without Python/ONNX | [Native ML](skills/native-ml-mql5/SKILL.md), [rolling learning](skills/ml-rolling-window-training/SKILL.md), [ML workflows](docs/native-ml-workflows.md) |
| Optimize parameters robustly | [Overfitting](skills/backtest-overfitting-prevention/SKILL.md), [walk-forward](skills/walk-forward-validation/SKILL.md) |

See [all 58 skills](skills/README.md) and [task workflows](docs/workflows.md). The original 45 skills retain their paths; v4 adds 13 native ML skills.

## Install / use

Clone the repository or download it. Copy selected folders from skills/ into your agent's configured skills directory (for example .agents/skills/ where supported, .cursor/skills/ for Cursor or .claude/skills/ for Claude Code; check your client version). Alternatively instruct the agent to read the relevant SKILL.md directly. The layout follows the [Agent Skills specification](https://agentskills.io/specification); automatic discovery depends on the client. Copying skills does not grant tool permissions. No external runtime dependencies are added to compiled EAs.

Example: "Use ea-code-audit and minimal-implementation. Inspect my EA, preserve the strategy and inputs, fix only reproduced defects, and report actual compilation/test results."

## Repository layout

- skills/ — portable skill folders, each with SKILL.md
- docs/ — workflow routing, research provenance and implementation plan
- evals/ — adversarial cases and evaluation protocol
- scripts/ — optional Python 3 standard-library development utilities
- tests/ — tests for repository utilities
- AGENTS.md — concise engineering guardrails

## Quality and evidence

Skills specify concrete contracts, failure modes, edge cases and acceptance criteria. Repository validation checks layout and evaluation coverage. It does not certify MQL5 compilation, broker execution, strategy profit or agent compliance.

Run:
```sh
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

[Research map](docs/research-map.md) links primary MetaQuotes documentation and statistical literature. [Evaluation protocol](evals/README.md) describes how to measure skill effectiveness; no model evaluation results are claimed.

## Sources and license

Original guidance draws on [MQL5 Programming for Traders](https://www.mql5.com/en/book), [MQL5 Reference](https://www.mql5.com/en/docs), MetaTrader Help and cited specialist literature. No MetaQuotes manual files are redistributed. MIT license for repository content; MetaQuotes marks belong to their owners. Trading involves risk; these materials are software-engineering guidance.
