# Test strategy

- Unit: simulator determinism, metric bounds, policy logic.
- Contract: telemetry JSON Schema and API compatibility.
- Integration: Java/Python/PostgreSQL boundaries.
- End-to-end: create scenario -> run simulation -> evaluate -> propose -> validate -> execute in simulator -> verify.
- Fault injection: duplicate, delay, out-of-order, consumer restart, DB failure and stale configuration.
- Research validation: multiple seeds, held-out scenarios, baselines, ablations and confidence intervals.
