# Proposed local research SLOs

These are targets for the prototype, not production guarantees.

| Indicator | Initial target |
|---|---|
| Experiment API availability | 99% during controlled local test window |
| Telemetry validation | 100% of malformed events rejected or quarantined |
| Idempotent processing | No duplicate durable effects in test suite |
| Decision safety | 100% of deliberately invalid test actions rejected |
| Reproducibility | Same seed/config yields identical simulator output |

Revise targets only with a documented rationale and measured evidence.
