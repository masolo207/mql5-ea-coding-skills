---
name: icustom-copybuffer-sync
description: >-
  Senior indicator-handle consumption: iCustom/IndicatorCreate, BarsCalculated,
  CopyBuffer indexing direction, buffer numbers, and release. Use whenever EAs read
  indicator buffers.
---

# iCustom / CopyBuffer sync (senior)

## Lifecycle

```text
handle = iCustom(symbol, period, path, ...) | IndicatorCreate(...)
→ while BarsCalculated(handle) < required (and !IsStopped): wait/backoff
→ CopyBuffer(handle, buffer_index, start, count, arr)
→ validate copied == expected policy
→ IndicatorRelease on teardown / param change
```

## Indexing (reference)

Copied timeseries/indicator data are counted **from present to past**. Decide `ArraySetAsSeries` explicitly and keep one convention in the EA.

`CopyBuffer` overloads: by position+count, by start time+count, by start/stop time.

## Failure modes seniors hunt

- Reading buffer before calculated → empty/partial → false signals
- Wrong buffer index vs `SetIndexBuffer` / plot mapping
- Leaking handles across input changes
- Chart symbol/TF vs handle symbol/TF mismatch
- Tester: still must sync; auto-loading of `iCustom` dependencies via `#property tester_indicator` when needed

## Sources

`icustom.htm`, `copybuffer.htm`, `barscalculated.htm`, `bufferdirection.htm`, `indicatorcreate.htm`, `indicatorrelease.htm`, book 5.5.*
