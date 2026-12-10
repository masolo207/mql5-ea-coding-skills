# EA change evidence

- Goal and non-goals:
- Baseline code hash, build, .set, account mode, instrument:
- Reproduction (actual log/trace or NOT RUN):
- Smallest causal patch:
- Intended behavioral differences (none for pure performance/refactor):
- Preserved behavior and compatibility:
- Dependencies added/removed:

| Check | Expected | Actual | Evidence path | PASS/FAIL/NOT RUN |
|---|---|---|---|---|

For speed: repeat baseline/candidate runs with same cache/agent/settings; record median and dispersion. Require identical strategy trace for behavior-preserving changes.

For broker differences: compare first causal mismatch, symbol specification, quote time basis and execution. Do not hide deviations using aggregate P/L.

For native testing: capture MetaEditor build, compiler log, fresh EX5 artifact, tester settings and reports. No inference from adapter tests.
