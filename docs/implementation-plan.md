# v3 implementation plan

Goal: practical Agent Skills for new and existing MT5 EAs; no runtime library or strategy changes implied.

1. Preserve all 31 original skill paths and MIT license; add focused workflows without nesting skill directories.
2. Route by task (audit, fix, speed, broker difference, new idea, quantitative validation, portfolio/risk). Keep selection narrow.
3. Research each new skill against relevant AlgoBook/API topics and supplement with primary methodology/firm documentation where appropriate.
4. For each skill specify observable invariants, workflow, edge cases, prohibited shortcuts, evidence and adversarial evaluation.
5. Add machine-readable cases and structural checks; provide an optional trace comparator to make regression/parity review actionable.
6. Verify repository content, run structural and script tests when Python is available; distinguish these checks from actual agent evaluation or native MT5 compilation.
7. Review changes via PR before merging; no claim of measured agent improvement until baseline vs skill evals are actually run.

## Scope
All 14 proposed topics are implemented as focused skills. The existing trade core remains reusable. No forced architecture, dependencies, trading filters or prop rules are introduced by skill activation. Existing skills are retained, not individually recertified.

## Release gate
Structural validation, deterministic tool tests, source map, manual review. Agent evaluations and MetaEditor tests require suitable external environments; report them as not run until observed.
