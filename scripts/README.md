# Optional development utilities

Python 3 standard library only. Not required by any EA.

- python scripts/validate_repo.py — check skill layout, frontmatter subset, case coverage.
- python scripts/compare_traces.py baseline.csv candidate.csv --key module --key event_id --ignore broker_ticket — strict value and order comparison. Keys must be unique and stable, input files sorted chronologically by caller. Returns 0 equal, 1 differences, 2 malformed input. No implicit float tolerance, clock conversion, causal alignment or statistical inference.
- python -m unittest discover -s tests -v — run utility tests.

For performance comparisons freeze all settings and trace the same events. Ignore fields only if they are proven irrelevant to the intended parity claim.
